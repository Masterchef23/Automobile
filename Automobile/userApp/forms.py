from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignUpForm(UserCreationForm):
    first_name=forms.CharField(max_length=20, required=False, help_text='optional')
    last_name=forms.CharField(max_length=20, required=False, help_text='optional')
    email=forms.EmailField(max_length=50, help_text='Enter a valid email address')

    class Meta:
        model=User
        fields=[
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        ]

class User_form(forms.ModelForm):
    class Meta:
        model = User
        fields=[
            "username",
            "first_name",
            "last_name",
        ]

class Profile_form(forms.ModelForm):
   gend =[
       ("Male", "Male"),
       ("Female", "Female"),
   ]

   profile_passport = forms.ImageField(required=False, label='profile picture')
   means_of_identity = forms.ImageField(required=False, label='Means of identity')
   particulars= forms.FileField(required=False, label='particulars')
   gender = forms.ChoiceField(choices=gend, required=True, widget=forms.RadioSelect)

   class Meta:
       model = Profile
       exclude = [
            "profile_id",
            "user",
    ]        
       

       widgets = {
           'date_of_birth': forms.NumberInput(attrs={'type': 'date'}),

    }