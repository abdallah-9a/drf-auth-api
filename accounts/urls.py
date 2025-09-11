from django.urls import path
from .views import (
    UserRegistrationView,
    UserLoginView,
    UserProfleView,
    ChangePasswordView,
)

urlpatterns = [
    path("register/", UserRegistrationView.as_view(), name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("profile/", UserProfleView.as_view(), name="profile"),
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
]
