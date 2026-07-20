from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Count
from django.shortcuts import render
from students.models import StudentProfile
from subjects.models import Subject
from quizzes.models import Quiz, Question, QuizAttempt

def home(request):
    stats={'students':StudentProfile.objects.count(),'subjects':Subject.objects.count(),'quizzes':Quiz.objects.count(),'questions':Question.objects.count(),'average':QuizAttempt.objects.aggregate(a=Avg('percentage'))['a'] or 0}
    return render(request,'home.html',{'stats':stats,'features':['Instant Feedback','Performance Tracking','Interactive Quizzes','Multiple Question Types','Detailed Reports','Learning Recommendations']})
@login_required
def student_dashboard(request):
    attempts=QuizAttempt.objects.filter(student=request.user).select_related('quiz__subject')[:8]
    agg=attempts.aggregate(avg=Avg('percentage'), high=Max('percentage'))
    return render(request,'dashboard/student.html',{'attempts':attempts,'avg':agg['avg'] or 0,'high':agg['high'] or 0,'subjects':Subject.objects.count()})
@staff_member_required
def admin_dashboard(request):
    return render(request,'dashboard/admin.html',{'students':StudentProfile.objects.count(),'subjects':Subject.objects.count(),'quizzes':Quiz.objects.count(),'questions':Question.objects.count(),'avg':QuizAttempt.objects.aggregate(a=Avg('percentage'))['a'] or 0})
