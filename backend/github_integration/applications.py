from allauth.socialaccount.models import SocialApp  # , SocialToken


def create_github_application(name, client_id, secret, provider_id):
    # Ensure SocialApp exists
    social_app, created = SocialApp.objects.get_or_create(
        provider="github",
        provider_id=provider_id,
        defaults={
            "name": name,
            "client_id": client_id,
            "secret": secret,
        },
    )
    if created:
        print("✅ Created GitHub SocialApp.")

    """
    # Link existing SocialTokens to the SocialApp
    tokens = SocialToken.objects.filter(account__provider="github", app__isnull=True)
    for token in tokens:
        token.app = social_app
        token.save()
        print(f"✅ Linked token for {token.account} to SocialApp.")
    """
