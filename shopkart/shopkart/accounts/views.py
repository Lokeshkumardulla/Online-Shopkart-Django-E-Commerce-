from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from .forms import AddressForm, ProfileForm, RegisterForm, UserForm
from .models import UserProfile

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        messages.success(request, "Account created.")
        return redirect("home")
    return render(request, "form.html", {"form": form, "title": "Create account"})

@login_required
def profile(request):
    obj, _ = UserProfile.objects.get_or_create(user=request.user)
    data = request.POST or None
    forms = [UserForm(data, instance=request.user), ProfileForm(data, instance=obj)]
    if data and all([f.is_valid() for f in forms]):
        for f in forms:
            f.save()
        messages.success(request, "Profile saved.")
        return redirect("profile")
    return render(request, "form.html", {"forms": forms, "title": "My profile"})

@login_required
def add_address(request):
    form = AddressForm(request.POST or None)
    if form.is_valid():
        form.instance.user = request.user
        form.save()
        messages.success(request, "Address saved.")
        return redirect("checkout")
    return render(request, "form.html", {"form": form, "title": "Add address"})

class ResetView(SuccessMessageMixin, PasswordResetView):
    template_name = "form.html"
    success_url = reverse_lazy("login")
    success_message = "If that email is registered, a reset link has been sent."
    extra_context = {"title": "Reset password"}
