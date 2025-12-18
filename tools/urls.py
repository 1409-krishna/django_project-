from django.urls import path
from . import views

urlpatterns = [
    path("jobs/", views.job_list_page, name="job_list_page"),
    path("api/jobs/", views.job_list_api, name="job_list_api"),
    path("jobs/<slug:job_id>/", views.job_detail_page, name="job_detail_page"),
    path("api/jobs/<slug:job_id>/", views.job_detail_api, name="job_detail_api"),
]
