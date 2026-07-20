from django.db import models
class Subject(models.Model):
    DIFFICULTY=[('Beginner','Beginner'),('Intermediate','Intermediate'),('Advanced','Advanced')]
    name=models.CharField(max_length=80, unique=True)
    description=models.TextField()
    image=models.ImageField(upload_to='subjects/', blank=True, null=True)
    difficulty=models.CharField(max_length=20, choices=DIFFICULTY, default='Beginner')
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
