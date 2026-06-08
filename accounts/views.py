import json

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import LoginForm, RegisterForm
from .models import UserProfile


User = get_user_model()


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.method == "GET":
        return render(request, "accounts/register.html", {"form": RegisterForm()})

    form = RegisterForm(request.POST)
    if not form.is_valid():
        return render(request, "accounts/register.html", {"form": form})

    username = form.cleaned_data["username"].strip()
    email = form.cleaned_data["email"].strip().lower()
    password = form.cleaned_data["password1"]
    city = (form.cleaned_data.get("city") or "").strip()

    user = User.objects.create_user(username=username, email=email, password=password)
    UserProfile.objects.create(user=user, city=city)
    login(request, user)
    return redirect("home")


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == "GET":
        return render(request, "accounts/login.html", {"form": LoginForm()})

    form = LoginForm(request.POST)
    if not form.is_valid():
        return render(request, "accounts/login.html", {"form": form})

    username = form.cleaned_data["username"].strip()
    password = form.cleaned_data["password"]

    user = authenticate(request, username=username, password=password)
    if not user:
        messages.error(request, "Invalid username or password")
        return render(request, "accounts/login.html", {"form": form})

    login(request, user)
    return redirect("home")


@login_required
def logout_view(request):
    logout(request)
    return redirect("accounts:login")


