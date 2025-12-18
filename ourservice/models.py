from django.db import models

# ----------------------------
#  CATEGORY (Job Types)
# ----------------------------
class JobCategory(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# ----------------------------
#  COMPANY
# ----------------------------
class Company(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    description = models.TextField()
    website = models.CharField(max_length=255, blank=True)
    address = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ----------------------------
#  JOB POST
# ----------------------------
class Job(models.Model):
    title = models.CharField(max_length=255)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    category = models.ForeignKey(JobCategory, on_delete=models.SET_NULL, null=True)
    location = models.CharField(max_length=255)
    salary = models.CharField(max_length=100, blank=True)
    job_type = models.CharField(
        max_length=50,
        choices=(
            ("Full Time", "Full Time"),
            ("Part Time", "Part Time"),
            ("Internship", "Internship"),
            ("Remote", "Remote"),
        )
    )
    description = models.TextField()
    requirements = models.TextField()
    last_date = models.DateField()
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.company.name}"


# ----------------------------
#  JOB SEEKER
# ----------------------------
class JobSeeker(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    skills = models.TextField()
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


# ----------------------------
#  JOB APPLICATION
# ----------------------------
class JobApplication(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE)
    cover_letter = models.TextField(blank=True)
    application_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=(
            ("Pending", "Pending"),
            ("Reviewed", "Reviewed"),
            ("Shortlisted", "Shortlisted"),
            ("Rejected", "Rejected"),
        ),
        default="Pending"
    )

    def __str__(self):
        return f"{self.seeker.full_name} → {self.job.title}"


# about model 
class About(models.Model):
    about_title = models.CharField(max_length=255)
    about_description = models.TextField()
    about_feature1 = models.CharField(max_length=255)
    about_feature2 = models.CharField(max_length=255)
    about_feature3 = models.CharField(max_length=255)
    about_img1 = models.ImageField(upload_to='about_images/', blank=True, null=True)
    about_img2 = models.ImageField(upload_to='about_images/', blank=True, null=True)
    about_img3 = models.ImageField(upload_to='about_images/', blank=True, null=True)
    about_img4 = models.ImageField(upload_to='about_images/', blank=True, null=True)

    def __str__(self):
        return self.about_title


