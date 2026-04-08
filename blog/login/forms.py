from django import forms
from .models import User

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['login', 'password', 'first_name', 'last_name', 'age']
        labels = {
            'login': 'Login',
            'password': 'Password',
            'first_name': 'First name',
            'last_name': 'Last name',
            'age': 'Age',
        }