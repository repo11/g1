from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Min
from django.http import HttpResponse
from django.shortcuts import render
from quizzes.models import QuizAttempt
from .models import PerformanceReport
@login_required
def performance(request):
    attempts=QuizAttempt.objects.filter(student=request.user).select_related('quiz__subject')
    agg=attempts.aggregate(avg=Avg('percentage'), high=Max('percentage'), low=Min('percentage'))
    recs=['Review Algebra','Practice Geometry','Improve Scientific Concepts','Study Technology Fundamentals']
    if request.GET.get('export')=='csv': return HttpResponse('Metric,Value\nAverage,%s\nHighest,%s\nLowest,%s' % (agg['avg'] or 0, agg['high'] or 0, agg['low'] or 0), content_type='text/csv')
    PerformanceReport.objects.get_or_create(student=request.user, defaults={'recommendations':'\n'.join(recs)})
    return render(request,'reports/performance.html',{'attempts':attempts,'avg':agg['avg'] or 0,'high':agg['high'] or 0,'low':agg['low'] or 0,'recs':recs})
