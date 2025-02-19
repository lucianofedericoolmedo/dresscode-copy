import requests
from allauth.socialaccount.models import SocialAccount, SocialToken
from allauth.socialaccount.providers.github.views import OAuth2LoginView
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views import View

from .adapters import CustomGitHubSocialAccountAdapter
from .models import GitHubApp, GitHubLinkedAccount
from .token_validation import refresh_github_token, token_required

GITHUB_API_BASE = "https://api.github.com"


def index(request):
    return render(request, "index.html")


class CustomGitHubLoginView(OAuth2LoginView, View):
    provider_id = "github"

    @property
    def adapter(self):
        return CustomGitHubSocialAccountAdapter()

    def dispatch(self, request, *args, **kwargs):
        if request.method == "GET":
            app_id = request.GET.get("app_id")
            if not app_id:
                return JsonResponse({"error": "Missing app_id parameter"}, status=400)

            social_app = GitHubApp.objects.filter(provider_id=app_id).first()
            if not social_app:
                return JsonResponse({"error": "Invalid GitHub App ID"}, status=400)

            request.session["github_social_app_id"] = social_app.provider_id

        return super().dispatch(request, *args, **kwargs)


@login_required
def github_callback(request):
    code = request.GET.get("code")
    if not code:
        return JsonResponse({"error": "GitHub OAuth failed. Missing code."}, status=400)

    app_id = request.session.get("github_social_app_id")
    if not app_id:
        return JsonResponse({"error": "No GitHub App selected."}, status=400)

    github_app = GitHubApp.objects.get(provider_id=app_id)
    client_id, client_secret = github_app.client_id, github_app.secret

    response = requests.post(
        "https://github.com/login/oauth/access_token",
        data={"client_id": client_id, "client_secret": client_secret, "code": code},
        headers={"Accept": "application/json"},
    )
    data = response.json()
    access_token = data.get("access_token")

    if not access_token:
        return JsonResponse(
            {"error": "Failed to get access token from GitHub"}, status=400
        )

    user_info_response = requests.get(
        url=f"{GITHUB_API_BASE}/users",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    user_info = user_info_response.json()

    social_account, _ = SocialAccount.objects.get_or_create(
        user=request.user, provider=github_app.provider
    )

    social_token, _ = SocialToken.objects.get_or_create(
        account=social_account, app=github_app
    )
    social_token.token = access_token
    social_token.save()

    social_account.extra_data["github_app_id"] = github_app.provider_id
    social_account.save()

    GitHubLinkedAccount.objects.get_or_create(
        user=request.user, social_account=social_account, github_app=github_app
    )

    request.session["github_username"] = user_info["login"]
    return redirect("/")


@login_required
def revoke_github_token(request):
    social_account = SocialAccount.objects.filter(
        user=request.user, provider="github"
    ).first()
    social_token = SocialToken.objects.filter(account=social_account).first()

    if social_token:
        social_token.delete()
        return JsonResponse({"message": "GitHub token revoked successfully."})

    return JsonResponse({"error": "No GitHub token found"}, status=400)


class GitHubAPI:
    """Handles API requests, authentication, and token refresh."""

    def __init__(self, social_token, user):
        self.social_token = social_token
        self.user = user
        self.headers = {"Authorization": f"token {self.social_token.token}"}

    def request(self, endpoint, params=None):
        """Make a GitHub API request and handle token expiration."""
        url = f"{GITHUB_API_BASE}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)

        if response.status_code == 401:  # Token expired, attempt refresh
            self.refresh_token()
            response = requests.get(url, headers=self.headers, params=params)

        return (
            response
            if response.status_code == 200
            else {"error": "Failed to fetch data", "status_code": response.status_code}
        )

    def refresh_token(self):
        """Refresh GitHub token if expired."""
        social_account = SocialAccount.objects.filter(
            user=self.user, provider="github"
        ).first()
        new_token = refresh_github_token(social_account)

        if new_token:
            self.social_token = new_token
            self.headers["Authorization"] = f"token {new_token.token}"


class GitHubDataFetcher:
    """Fetches GitHub-related data (organizations, repositories, insights)."""

    def __init__(self, api_client):
        self.api = api_client

    def get_organizations(self):
        """Fetch user's organizations."""
        return self.api.request("user/orgs")

    def get_repositories(self):
        """Fetch user's repositories."""
        return self.api.request("user/repos")

    def get_contributors(self, owner, repo):
        """Fetch repository contributors."""
        return self.api.request(f"repos/{owner}/{repo}/contributors")

    def get_commits(self, owner, repo, limit=10):
        """Fetch latest commits."""
        return self.api.request(
            f"repos/{owner}/{repo}/commits", params={"per_page": limit}
        )

    def get_pull_requests(self, owner, repo, limit=10):
        """Fetch latest pull requests."""
        return self.api.request(
            f"repos/{owner}/{repo}/pulls", params={"per_page": limit, "state": "all"}
        )

    def get_repo_insights(self, owner, repo):
        """Fetch repository insights (contributors, commits, PRs)."""
        cache_key = f"user/{self.api.user.id}/{owner}/{repo}/insights"

        if cached_data := cache.get(cache_key):
            return cached_data

        contributors = self.get_contributors(owner, repo)
        if isinstance(contributors, dict) and "error" in contributors:
            return contributors

        commits = self.get_commits(owner, repo)
        if isinstance(commits, dict) and "error" in commits:
            return commits

        pull_requests = self.get_pull_requests(owner, repo)
        if isinstance(pull_requests, dict) and "error" in pull_requests:
            return pull_requests

        insights = {
            "contributors": [
                {"username": c["login"], "commits": c["contributions"]}
                for c in contributors.json()
            ],
            "latest_commits": [
                {
                    "hash": c["sha"],
                    "message": c["commit"]["message"],
                    "author": c["commit"]["author"]["name"],
                }
                for c in commits.json()
            ],
            "latest_pull_requests": [
                {
                    "id": pr["id"],
                    "title": pr["title"],
                    "state": pr["state"],
                    "author": pr["user"]["login"],
                    "merged": pr["merged_at"] is not None,
                }
                for pr in pull_requests.json()
            ],
        }

        cache.set(cache_key, insights, timeout=600)  # Cache for 10 minutes
        return insights


@login_required
@token_required
def get_github_data(request):
    """API view to fetch GitHub organizations and repositories."""
    api_client = GitHubAPI(request.social_token, request.user)
    fetcher = GitHubDataFetcher(api_client)

    orgs = fetcher.get_organizations()
    if isinstance(orgs, dict) and "error" in orgs:
        return JsonResponse({"error": orgs["error"]}, status=orgs["status_code"])

    repos = fetcher.get_repositories()
    if isinstance(repos, dict) and "error" in repos:
        return JsonResponse({"error": repos["error"]}, status=repos["status_code"])

    return JsonResponse({"organizations": orgs.json(), "repositories": repos.json()})


@login_required
@token_required
def get_repo_insights(request, owner, repo):
    """API view to fetch GitHub repository insights."""
    api_client = GitHubAPI(request.social_token, request.user)
    fetcher = GitHubDataFetcher(api_client)

    insights = fetcher.get_repo_insights(owner, repo)
    if isinstance(insights, dict) and "error" in insights:
        return JsonResponse(
            {"error": insights["error"]}, status=insights["status_code"]
        )

    return JsonResponse(insights, safe=False)
