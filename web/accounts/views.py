from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView
from django.views.generic.edit import FormView

from accounts.forms import RegisterForm, LoginForm

User = get_user_model()


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True


class RegisterView(FormView):
    template_name = "accounts/register.html"
    form_class = RegisterForm
    success_url = reverse_lazy("login")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("profile")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class UserLogoutView(LogoutView):
    """Custom Logout view."""


class AccountProfileView(LoginRequiredMixin, TemplateView):
    template_name = "accounts/profile.html"


class AccountProfileDeleteView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        email = request.POST.get("email")

        try:
            user = User.objects.get(email=email)
            user.delete()
            messages.success(request, "User deleted successfully.")
        except User.DoesNotExist:
            messages.error(request, "User not found.")

        return redirect("profile")
