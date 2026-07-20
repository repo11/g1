from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Subject
@login_required
def subject_list(request):
    return render(request,'subjects/list.html',{'subjects':Subject.objects.prefetch_related('quizzes')})
