from django.urls import path
from accounts.views import (
    RegisterView,
    CustomLoginView,
    LogoutView,
    AccountProfileView,
    AccountProfileDeleteView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", AccountProfileView.as_view(), name="profile"),
    path("profile/delete/", AccountProfileDeleteView.as_view(), name="delete-account"),
]