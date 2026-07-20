from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Quiz, Question, QuizAttempt
@login_required
def quiz_detail(request, pk):
    quiz=get_object_or_404(Quiz,pk=pk); questions=list(quiz.questions.all())
    if request.method=='POST':
        if not questions: messages.error(request,'This quiz has no questions yet.'); return redirect('subject_list')
        correct=0; answers={}
        for q in questions:
            ans=request.POST.get(f'q{q.id}',''); answers[str(q.id)]=ans
            if q.is_correct(ans): correct+=1
        pct=round((correct/len(questions))*100,2); start=request.session.pop(f'quiz_{pk}_start',None)
        taken=timedelta(seconds=max(0, int(timezone.now().timestamp()-float(start)))) if start else None
        attempt=QuizAttempt.objects.create(student=request.user,quiz=quiz,score=correct,percentage=pct,time_taken=taken,answers=answers)
        messages.success(request,'Quiz submitted with instant feedback.'); return redirect('quiz_result', pk=attempt.pk)
    request.session[f'quiz_{pk}_start']=timezone.now().timestamp()
    return render(request,'quizzes/detail.html',{'quiz':quiz,'questions':questions})
@login_required
def quiz_result(request, pk):
    attempt=get_object_or_404(QuizAttempt,pk=pk,student=request.user)
    return render(request,'quizzes/result.html',{'attempt':attempt})
@login_required
def history(request):
    attempts=QuizAttempt.objects.filter(student=request.user).select_related('quiz__subject')
    if request.GET.get('export')=='csv':
        lines=['Date,Subject,Quiz,Score,Percentage,Time Taken,Status']+[f'{a.completed_at:%Y-%m-%d},{a.quiz.subject.name},{a.quiz.title},{a.score},{a.percentage},{a.time_taken or ""},{a.badge()}' for a in attempts]
        return HttpResponse('\n'.join(lines),content_type='text/csv',headers={'Content-Disposition':'attachment; filename="score_history.csv"'})
    return render(request,'quizzes/history.html',{'attempts':attempts})
