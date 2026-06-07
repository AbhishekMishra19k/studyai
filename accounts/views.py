from django.contrib.auth import get_user_model, login
from django.shortcuts import redirect, render
from django.views import View

from .forms import RegisterForm
from .models import UserProfile


class RegisterView(View):
    template_name = "accounts/register.html"

    def get(self, request):
        form = RegisterForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = RegisterForm(request.POST)
        if not form.is_valid():
            return render(request, self.template_name, {"form": form})

        User = get_user_model()
        name = form.cleaned_data["name"].strip()
        email = form.cleaned_data["email"].strip().lower()
        password = form.cleaned_data["password"]
        city = form.cleaned_data.get("city", "").strip()

        user = User.objects.create_user(username=email, email=email, password=password)
        UserProfile.objects.create(user=user, name=name, city=city)
        login(request, user)
        return redirect("helping_ai:home")

