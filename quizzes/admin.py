from django.contrib import admin
from .models import Quiz, Question, QuizAttempt
admin.site.register(Quiz)
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin): list_display=('question_text','question_type','subject','difficulty')
@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin): list_display=('student','quiz','score','percentage','completed_at')
