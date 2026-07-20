from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.contrib.auth.views import LoginView
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView
from students.models import StudentProfile
from .forms import RegisterForm, EmailAuthenticationForm, ProfileForm


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'authentication/register.html'
    success_url = reverse_lazy('student_dashboard')

    @transaction.atomic
    def form_valid(self, form):
        user = form.save(commit=False)
        user.username = form.cleaned_data['email']
        user.email = form.cleaned_data['email']
        user.save()
        StudentProfile.objects.create(user=user, student_id=form.cleaned_data['student_id'])
        group, _ = Group.objects.get_or_create(name='Student')
        user.groups.add(group)
        login(self.request, user)
        messages.success(self.request, 'Welcome! Your student account is ready.')
        return redirect(self.success_url)


class EmailLoginView(LoginView):
    authentication_form = EmailAuthenticationForm
    template_name = 'authentication/login.html'

    def form_valid(self, form):
        if not form.cleaned_data.get('remember_me'):
            self.request.session.set_expiry(0)
        messages.success(self.request, 'You are now signed in.')
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, UpdateView):
    form_class = ProfileForm
    template_name = 'authentication/profile.html'
    success_url = reverse_lazy('student_dashboard')

    def get_object(self):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Profile updated.')
        return super().form_valid(form)
