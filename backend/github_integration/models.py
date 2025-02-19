from allauth.socialaccount.models import SocialAccount, SocialApp
from django.conf import settings
from django.db import models


# GitHub App model remains the same.
class GitHubApp(SocialApp):
    """
    Represents a GitHub App. This subclass allows you to manage different GitHub Apps in your system.
    """

    pass


class GitHubLinkedAccount(models.Model):
    """
    This model associates a user with a specific GitHub App.
    """

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    social_account = models.OneToOneField(
        SocialAccount, on_delete=models.CASCADE
    )  # Link to SocialAccount
    github_app = models.ForeignKey(
        GitHubApp, on_delete=models.SET_NULL, null=True, blank=True
    )
    extra_data = models.JSONField(
        default=dict
    )  # To store any extra data (e.g., OAuth tokens, additional user data)

    def __str__(self):
        return f"GitHub Linked Account of {self.user.username}"
