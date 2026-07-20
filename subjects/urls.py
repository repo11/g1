from django.urls import path
from .views import subject_list
urlpatterns=[path('', subject_list, name='subject_list')]
