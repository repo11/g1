from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView
from authentication.views import RegisterView, EmailLoginView, ProfileView
from dashboard.views import home, student_dashboard, admin_dashboard
urlpatterns = [
 path('admin/', admin.site.urls), path('', home, name='home'),
 path('register/', RegisterView.as_view(), name='register'), path('login/', EmailLoginView.as_view(), name='login'), path('logout/', LogoutView.as_view(), name='logout'), path('profile/', ProfileView.as_view(), name='profile'),
 path('dashboard/', student_dashboard, name='student_dashboard'), path('staff/dashboard/', admin_dashboard, name='admin_dashboard'),
 path('subjects/', include('subjects.urls')), path('quizzes/', include('quizzes.urls')), path('reports/', include('reports.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
