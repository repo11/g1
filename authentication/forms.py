import re
from django import forms
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from students.models import StudentProfile
User=get_user_model()
class RegisterForm(UserCreationForm):
    first_name=forms.CharField(max_length=50)
    last_name=forms.CharField(max_length=50)
    email=forms.EmailField()
    student_id=forms.CharField(max_length=30)
    class Meta: model=User; fields=('first_name','last_name','email','student_id','password1','password2')
    def clean_first_name(self):
        v=self.cleaned_data['first_name'];
        if not v.replace(' ','').isalpha(): raise forms.ValidationError('First name must contain alphabetic characters only.')
        return v
    def clean_last_name(self):
        v=self.cleaned_data['last_name'];
        if not v.replace(' ','').isalpha(): raise forms.ValidationError('Last name must contain alphabetic characters only.')
        return v
    def clean_email(self):
        email=self.cleaned_data['email'].lower()
        if User.objects.filter(email=email).exists(): raise forms.ValidationError('Email is already registered.')
        return email
    def clean_student_id(self):
        sid=self.cleaned_data['student_id']
        if StudentProfile.objects.filter(student_id=sid).exists(): raise forms.ValidationError('Student ID already exists.')
        return sid
    def clean_password1(self):
        p=self.cleaned_data.get('password1','')
        if not re.search(r'[A-Z]',p) or not re.search(r'[a-z]',p) or not re.search(r'\d',p) or not re.search(r'[^A-Za-z0-9]',p):
            raise forms.ValidationError('Password needs uppercase, lowercase, number, and special character.')
        return p
class EmailAuthenticationForm(AuthenticationForm):
    username=forms.EmailField(label='Email')
    remember_me=forms.BooleanField(required=False)
    def clean(self):
        email=self.cleaned_data.get('username','').lower(); password=self.cleaned_data.get('password')
        user=User.objects.filter(email=email).first()
        self.cleaned_data['username']=user.username if user else email
        return super().clean()
class ProfileForm(forms.ModelForm):
    student_id=forms.CharField(max_length=30)
    class Meta: model=User; fields=('first_name','last_name','email')
