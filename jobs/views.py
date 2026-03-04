from django.shortcuts import render
from .models import Job
from django.db.models import Q

def job_list(request):
    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )
    else:
        jobs = Job.objects.all()

    return render(request, 'jobs/job_list.html', {'jobs': jobs})