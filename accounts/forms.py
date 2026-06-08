from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterForm(UserCreationForm):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    city = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = ("username", "email", "city", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=commit)
        return user


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

