from django import forms
from django.contrib.auth.models import User


class RegisterForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField(max_length=254)
    password = forms.CharField(widget=forms.PasswordInput)
    city = forms.CharField(max_length=255, required=False)

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email

