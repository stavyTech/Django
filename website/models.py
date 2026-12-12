
from django.db import models


class ContactMessage(models.Model):

    SERVICE_CHOICES = [
        ('Frontend Development (React)', 'Frontend Development (React)'),
        ('Landing Page Design & Build', 'Landing Page Design & Build'),
        ('Business Website', 'Business Website'),
        ('E-commerce Frontend', 'E-commerce Frontend'),
        ('Dashboard / Web App', 'Dashboard / Web App'),
        ('UI/UX Design (Figma)', 'UI/UX Design (Figma)'),
        ('Website Redesign', 'Website Redesign'),
        ('SEO Optimization', 'SEO Optimization'),
        ('Full-time Remote Position', 'Full-time Remote Position'),
        ("Other / Let's Discuss", "Other / Let's Discuss"),
    ]

    BUDGET_CHOICES = [
        ('Under $500', 'Under $500'),
        ('$500 – $1,000', '$500 – $1,000'),
        ('$1,000 – $3,000', '$1,000 – $3,000'),
        ('$3,000 – $5,000', '$3,000 – $5,000'),
        ('$5,000 – $10,000', '$5,000 – $10,000'),
        ('$10,000+', '$10,000+'),
        ('Open to Discussion', 'Open to Discussion'),
    ]

    TIMELINE_CHOICES = [
        ('ASAP (within 1 week)', 'ASAP (within 1 week)'),
        ('2 – 4 weeks', '2 – 4 weeks'),
        ('1 – 2 months', '1 – 2 months'),
        ('2 – 3 months', '2 – 3 months'),
        ('Flexible / No rush', 'Flexible / No rush'),
    ]

    REFERRAL_CHOICES = [
        ('Google Search', 'Google Search'),
        ('LinkedIn', 'LinkedIn'),
        ('Upwork / Freelance Platform', 'Upwork / Freelance Platform'),
        ('GitHub', 'GitHub'),
        ('Twitter / X', 'Twitter / X'),
        ('Referral from a Friend', 'Referral from a Friend'),
        ('Other', 'Other'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    company = models.CharField(max_length=200, blank=True)

    service = models.CharField(max_length=100, choices=SERVICE_CHOICES)
    budget = models.CharField(max_length=100, choices=BUDGET_CHOICES)
    timeline = models.CharField(
        max_length=50, choices=TIMELINE_CHOICES, blank=True
    )
    message = models.CharField(max_length=2000)
    referral_source = models.CharField(
        max_length=100, choices=REFERRAL_CHOICES, blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# GENERAL ADMIN MANAGEMENT/////////


# BLOG POST MODEL
class BlogPost(models.Model):

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=250)
    image = models.ImageField(
        upload_to='blog_images/',
        blank=True,
        null=True
    )
    content = models.TextField()
    excerpt = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


# PROJECT MODEL
class Project(models.Model):

    title = models.CharField(max_length=200)
    image = models.ImageField(
        upload_to='project_images/',
        blank=True,
        null=True
    )
    description = models.TextField()
    technologies = models.CharField(max_length=500, blank=True)
    live_link = models.URLField(blank=True)
    github_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# EXPERIENCE MODEL
class Experience(models.Model):

    company = models.CharField(max_length=200)
    job_title = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    currently_working = models.BooleanField(default=False)
    description = models.TextField()

    def __str__(self):
        return f"{self.job_title} - {self.company}"


# SERVICES MODEL
class Service(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(
        upload_to='service_images/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# EDUCATION MODEL
class Education(models.Model):

    institution = models.CharField(max_length=200)
    qualification = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200, blank=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.qualification} - {self.institution}"




