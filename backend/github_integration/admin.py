from django.contrib import admin

from .models import GitHubApp, GitHubLinkedAccount

admin.site.register(GitHubApp)
admin.site.register(GitHubLinkedAccount)
