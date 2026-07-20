from django.urls import path
from .views import performance
urlpatterns=[path('performance/', performance, name='performance_report')]
