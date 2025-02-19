from django.urls import path

from . import views

app_name = "github"

urlpatterns = [
    path("", views.index, name="index"),
    path("login/callback/", views.github_callback, name="github_callback"),
    path("login/", views.CustomGitHubLoginView.as_view(), name="sso_github"),
    path("info/", views.get_github_data, name="get_github_data"),
    path("revoke-token/", views.revoke_github_token, name="revoke_github_token"),
    path(
        "insights/<str:owner>/<str:repo>/",
        views.get_repo_insights,
        name="repo_insights",
    ),
]
