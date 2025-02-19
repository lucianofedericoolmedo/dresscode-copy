from typing import Any

from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.socialaccount.models import SocialToken
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.http import HttpRequest

from .models import GitHubApp, GitHubLinkedAccount


class CustomGitHubSocialAccountAdapter(DefaultSocialAccountAdapter):
    def is_open_for_signup(self, request: HttpRequest, sociallogin: Any):
        return getattr(settings, "ACCOUNT_ALLOW_REGISTRATION", True)

    def get_provider(self, request=None, provider=None):
        if provider is None:
            provider = "github"  # Default to github if not provided
        return super().get_provider(request, provider)

    def pre_social_login(self, request, sociallogin):
        """Automatically assign the correct GitHub App to the user"""
        # Choose the correct GitHub App (Logic: Based on a request param, domain, etc.)
        app_id = request.GET.get("github_app_id")
        if not app_id:
            raise ValueError("⚠️ GitHub App ID missing in request!")

        try:
            app = GitHubApp.objects.get(provider_id=app_id)
        except ObjectDoesNotExist:
            raise ValueError(f"⚠️ No GitHub App found with ID: {app_id}")

        # Ensure SocialAccount is linked to SocialApp (GitHub App)
        sociallogin.account.extra_data["github_app_id"] = app.provider_id
        sociallogin.account.save()

    def save_token(self, request, token, account, **kwargs):
        """Ensure each SocialToken is linked to the correct GitHub App"""
        github_app_id = account.extra_data.get("github_app_id")
        if not github_app_id:
            raise ValueError("⚠️ No GitHub App ID associated with the account.")

        try:
            github_app = GitHubApp.objects.get(provider_id=github_app_id)
        except GitHubApp.DoesNotExist:
            raise ValueError("⚠️ GitHub App not found during token saving.")

        # Create or update the SocialToken associated with this GitHub App
        social_token, created = SocialToken.objects.get_or_create(
            account=account, app=github_app
        )
        social_token.token = token.token
        social_token.token_secret = token.token_secret
        social_token.expires_at = token.expires_at
        social_token.save()

        # Link the user's GitHub account with this GitHub App in the GitHubLinkedAccount model
        linked_account, created = GitHubLinkedAccount.objects.get_or_create(
            user=account.user, social_account=account, github_app=github_app
        )
        linked_account.save()

    def populate_user(self, request, sociallogin, data):
        """Populate user data with GitHub-specific details."""
        user = super().populate_user(request, sociallogin, data)
        user.github_username = data.get("login", "")
        return user
