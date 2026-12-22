from django.contrib.auth import views as auth
from django.urls import path, reverse_lazy
from . import views
urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", auth.LoginView.as_view(template_name="form.html", extra_context={"title": "Log in"}), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("address/", views.add_address, name="add_address"),
    path("forgot/", views.ResetView.as_view(), name="password_reset"),
    path("reset/<uidb64>/<token>/", auth.PasswordResetConfirmView.as_view(template_name="form.html",
         success_url=reverse_lazy("login"), extra_context={"title": "Set new password"}), name="password_reset_confirm"),
]
