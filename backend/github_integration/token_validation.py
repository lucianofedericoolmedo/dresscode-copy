from datetime import datetime, timedelta

import requests
from allauth.socialaccount.models import SocialAccount, SocialToken
from django.core.cache import cache
from django.http import JsonResponse

# Cache duration for user data (e.g., 1 hour) ?
CACHE_TIMEOUT_USER_DATA = timedelta(days=15)

# Cache duration for token refresh (e.g., 1 month)
CACHE_TIMEOUT_TOKEN_REFRESH = timedelta(days=30)


# Utility function to refresh the GitHub token
def refresh_github_token(social_account):
    social_token = SocialToken.objects.filter(account=social_account).first()

    if not social_token:
        return None

    # TODO: Maybe check if SocialToken was created recently we may not to refresh the github_token ???

    # Check the cache to see if the token has been refreshed recently
    cache_key = f"github_token_last_refreshed_{social_account.user.id}"
    last_refreshed = cache.get(cache_key)

    if (
        last_refreshed
        and (datetime.now() - last_refreshed) < CACHE_TIMEOUT_TOKEN_REFRESH
    ):
        # Token was refreshed recently, skip refreshing
        return social_token

    # If cache is empty or the token needs refreshing
    refresh_token = social_token.token  # Assuming we store the refresh token separately
    app = social_token.app
    # Prepare the request for refreshing the token
    url = "https://github.com/login/oauth/access_token"
    data = {
        "client_id": app.client_id,
        "client_secret": app.secret,
        "refresh_token": refresh_token,
        "grant_type": "refresh_token",
    }

    response = requests.post(url, data=data, headers={"Accept": "application/json"})

    if response.status_code == 200:
        response_data = response.json()
        new_access_token = response_data.get("access_token")

        if new_access_token:
            # Update the token in the database
            social_token.token = new_access_token
            social_token.save()

            # Cache the refresh timestamp (set expiry for the cache)
            cache.set(cache_key, datetime.now(), timeout=CACHE_TIMEOUT_TOKEN_REFRESH)
            return social_token

    return None


# Decorator to check and refresh token before making requests
def token_required(func):
    def wrapper(request, *args, **kwargs):
        user = request.user
        social_account = SocialAccount.objects.filter(
            user=user, provider="github"
        ).first()

        if not social_account:
            return JsonResponse({"error": "GitHub account not linked"}, status=400)

        # Get the token and check if we need to refresh
        social_token = SocialToken.objects.filter(account=social_account).first()

        if not social_token:
            return JsonResponse({"error": "GitHub token not found"}, status=401)

        request.social_token = social_token
        return func(request, *args, **kwargs)

    return wrapper
