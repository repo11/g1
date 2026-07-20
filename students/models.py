from django.conf import settings
from django.db import models

class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    student_id = models.CharField(max_length=30, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.user.get_full_name()} ({self.student_id})'
