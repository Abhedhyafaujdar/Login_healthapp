from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, USER_TYPE_CHOICES

class SignupForm(UserCreationForm):
    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES, widget=forms.Select)
    profile_picture = forms.ImageField(required=False, widget=forms.FileInput)

    class Meta:
        model = CustomUser
        fields = [
            'username', 'first_name', 'last_name', 'email', 'user_type',
            'address_line1', 'city', 'state', 'pincode', 'profile_picture',
            'password1', 'password2'
        ]
        widgets = {
            'address_line1': forms.TextInput(attrs={'placeholder': 'Enter your address'}),
            'city': forms.TextInput(attrs={'placeholder': 'Enter your city'}),
            'state': forms.TextInput(attrs={'placeholder': 'Enter your state'}),
            'pincode': forms.TextInput(attrs={'placeholder': 'Enter your pincode'}),
        }
