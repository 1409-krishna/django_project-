from django.shortcuts import render
from ourservice.models import Company, Job, JobCategory, JobSeeker, JobApplication, About


def index(request):
    about_section=  About.objects.all()
    data={
        'about_section': about_section
    }
    return render(request, 'index.html',data)


def about_page(request):
    company = Company.objects.first()
    return render(request, 'about.html', {'company': company})


def services(request):
    categories = JobCategory.objects.all()
    return render(request, 'category.html', {'categories': categories})


def contact(request):
    return render(request, 'contact.html')


def blog(request):
    jobs = Job.objects.all().order_by('-posted_at')
    return render(request, 'joblist.html', {'jobs': jobs})


def joblist(request):
    jobs = Job.objects.all().order_by('-posted_at')
    return render(request, 'joblist.html', {'jobs': jobs})


def jobdetail(request, id):
    job = Job.objects.get(id=id)
    return render(request, 'jobdetail.html', {'job': job})


def testimonial(request):
    return render(request, 'testimonial.html')


def page_404(request):
    return render(request, '404.html')
