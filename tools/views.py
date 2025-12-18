import requests
from django.http import JsonResponse
from django.shortcuts import render


# -------------------------------------------
# 🔥 API: Fetch all jobs (External Public API)
# -------------------------------------------
def job_list_api(request):
    url = "https://www.arbeitnow.com/api/job-board-api"
    try:
        response = requests.get(url)
        data = response.json()

        # Return ONLY the list of jobs
        return JsonResponse(data.get("data", []), safe=False)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# -------------------------------------------
# 🔥 PAGE: Job List HTML page
# -------------------------------------------
def job_list_page(request):
    return render(request, "job_list.html")   # your templates file


# -------------------------------------------
# 🔥 API: Fetch single job based on ID (External)
# Note: External API does NOT support direct /job/{id}
# So we search by ID manually.
# -------------------------------------------
def job_detail_api(request, job_id):
    url = "https://www.arbeitnow.com/api/job-board-api"

    try:
        response = requests.get(url)
        data = response.json().get("data", [])

        # Search job manually
        selected_job = None
        for job in data:
            if str(job.get("slug", "")) == str(job_id):
                selected_job = job
                break

        if selected_job:
            return JsonResponse(selected_job, safe=False)
        else:
            return JsonResponse({"error": "Job not found"}, status=404)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# -------------------------------------------
# 🔥 PAGE: Job Detail HTML page
# -------------------------------------------
def job_detail_page(request, job_id):
    return render(request, "job_detail.html", {"job_id": job_id})
