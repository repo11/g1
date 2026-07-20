from decimal import Decimal, InvalidOperation
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from subjects.models import Subject

class Quiz(models.Model):
    title=models.CharField(max_length=150)
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE,related_name='quizzes')
    duration=models.PositiveIntegerField(default=15, help_text='Duration in minutes')
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=('title','subject')
    def __str__(self): return self.title

class Question(models.Model):
    MULTIPLE_CHOICE='mcq'; TRUE_FALSE='tf'; NUMERIC='numeric'
    TYPES=[(MULTIPLE_CHOICE,'Multiple Choice'),(TRUE_FALSE,'True/False'),(NUMERIC,'Numeric')]
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE,related_name='questions')
    quiz=models.ForeignKey(Quiz,on_delete=models.CASCADE,related_name='questions',null=True,blank=True)
    question_type=models.CharField(max_length=20,choices=TYPES)
    question_text=models.TextField()
    options=models.JSONField(default=list, blank=True)
    answer=models.CharField(max_length=255)
    explanation=models.TextField(blank=True)
    difficulty=models.CharField(max_length=20,default='Beginner')
    tolerance=models.DecimalField(max_digits=8, decimal_places=3, default=0)
    def clean(self):
        if self.question_type==self.MULTIPLE_CHOICE:
            if not isinstance(self.options,list) or len(self.options)<4: raise ValidationError('Multiple choice questions need at least four options.')
            if len(set(self.options)) != len(self.options): raise ValidationError('Options must not contain duplicates.')
            if self.answer not in self.options: raise ValidationError('Correct answer must exist in options.')
        if self.question_type==self.TRUE_FALSE and self.answer not in ['True','False']: raise ValidationError('True/False answer must be True or False.')
        if self.question_type==self.NUMERIC:
            try: Decimal(str(self.answer))
            except InvalidOperation: raise ValidationError('Numeric answer must be a valid number.')
    def is_correct(self, response):
        if self.question_type==self.NUMERIC:
            try: return abs(Decimal(str(response))-Decimal(str(self.answer))) <= self.tolerance
            except Exception: return False
        return str(response).strip().lower()==self.answer.strip().lower()
    def __str__(self): return self.question_text[:70]

class QuizAttempt(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='quiz_attempts')
    quiz=models.ForeignKey(Quiz,on_delete=models.CASCADE,related_name='attempts')
    score=models.PositiveIntegerField(default=0)
    percentage=models.DecimalField(max_digits=5, decimal_places=2, default=0)
    completed_at=models.DateTimeField(auto_now_add=True)
    time_taken=models.DurationField(null=True, blank=True)
    answers=models.JSONField(default=dict, blank=True)
    def badge(self):
        return 'Gold' if self.percentage>=85 else 'Silver' if self.percentage>=65 else 'Bronze'
