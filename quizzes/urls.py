from django.urls import path
from .views import quiz_detail, quiz_result, history
urlpatterns=[path('<int:pk>/',quiz_detail,name='quiz_detail'),path('result/<int:pk>/',quiz_result,name='quiz_result'),path('history/',history,name='score_history')]
