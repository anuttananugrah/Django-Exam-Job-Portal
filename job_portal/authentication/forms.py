from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegForm(UserCreationForm):
    class Meta:
        model=User
        fields=["first_name","last_name","username","email","password1","password2"]
        widgets={
            "first_name":forms.TextInput(attrs={"paceholder":"First Name","class":"form_control"}),
            "last_name":forms.TextInput(attrs={"paceholder":"Last Name","class":"form_control"}),
            "email":forms.EmailInput(attrs={"paceholder":"Last Name","class":"form_control"}),
            "username":forms.TextInput(attrs={"paceholder":"username","class":"form_control"}),
            "password1":forms.PasswordInput(attrs={"paceholder":"First Name","class":"form_control"}),
            "password2":forms.PasswordInput(attrs={"paceholder":"First Name","class":"form_control"}),
        }

class LoginForm(forms.Form):
    username=forms.CharField(max_length=100,widget=forms.TextInput(attrs={'placeholder':'Enter Username','class':'form-control'})) 
    password=forms.CharField(max_length=100,widget=forms.PasswordInput(attrs={'placeholder':'Enter Password','class':'form-control'})) 
          