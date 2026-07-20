import re
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from students.models import StudentProfile

User = get_user_model()


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50)
    email = forms.EmailField()
    student_id = forms.CharField(max_length=30)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'student_id', 'password1', 'password2')

    def clean_first_name(self):
        value = self.cleaned_data['first_name'].strip()
        if not value.replace(' ', '').isalpha():
            raise forms.ValidationError('First name must contain alphabetic characters only.')
        return value

    def clean_last_name(self):
        value = self.cleaned_data['last_name'].strip()
        if not value.replace(' ', '').isalpha():
            raise forms.ValidationError('Last name must contain alphabetic characters only.')
        return value

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists() or User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError('Email is already registered.')
        return email

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id'].strip()
        if StudentProfile.objects.filter(student_id__iexact=student_id).exists():
            raise forms.ValidationError('Student ID already exists.')
        return student_id

    def clean_password1(self):
        password = self.cleaned_data.get('password1', '')
        if not re.search(r'[A-Z]', password) or not re.search(r'[a-z]', password) or not re.search(r'\d', password) or not re.search(r'[^A-Za-z0-9]', password):
            raise forms.ValidationError('Password needs uppercase, lowercase, number, and special character.')
        return password


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label='Email')
    remember_me = forms.BooleanField(required=False)

    def clean(self):
        email = self.cleaned_data.get('username', '').strip().lower()
        user = User.objects.filter(email__iexact=email).first()
        self.cleaned_data['username'] = user.get_username() if user else email
        return super().clean()


class ProfileForm(forms.ModelForm):
    student_id = forms.CharField(max_length=30)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'student_id')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        profile = getattr(self.instance, 'student_profile', None)
        if profile:
            self.fields['student_id'].initial = profile.student_id

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id'].strip()
        qs = StudentProfile.objects.filter(student_id__iexact=student_id)
        if self.instance and self.instance.pk:
            qs = qs.exclude(user=self.instance)
        if qs.exists():
            raise forms.ValidationError('Student ID already exists.')
        return student_id

    def save(self, commit=True):
        user = super().save(commit=commit)
        student_id = self.cleaned_data['student_id']
        if commit:
            StudentProfile.objects.update_or_create(user=user, defaults={'student_id': student_id})
        return user
