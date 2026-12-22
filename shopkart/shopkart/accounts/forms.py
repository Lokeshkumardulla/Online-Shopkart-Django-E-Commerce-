from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Address, User, UserProfile

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email"]

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]

class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["phone"]

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ["user"]
