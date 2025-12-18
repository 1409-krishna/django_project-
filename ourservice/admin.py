from django.contrib import admin
from .models import JobCategory, Company, Job, JobSeeker, JobApplication, About

admin.site.register(JobCategory)
admin.site.register(Company)
admin.site.register(Job)
admin.site.register(JobSeeker)
admin.site.register(JobApplication)
admin.site.register(About)