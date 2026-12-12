
from django.contrib import admin
from .models import (
    ContactMessage,
    BlogPost,
    Education,
    Experience,
    Project,
    Service,
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'email',
        'service',
        'budget',
        'created_at',
    )
    search_fields = (
        'first_name',
        'last_name',
        'email',
        'company',
    )
    list_filter = (
        'service',
        'budget',
        'timeline',
        'created_at',
    )
    ordering = ('-created_at',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'created_at', 'updated_at')
    search_fields = ('title', 'content', 'excerpt')
    list_filter = ('status', 'created_at')
    ordering = ('-created_at',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'featured', 'created_at')
    search_fields = ('title', 'description', 'technologies')
    list_filter = ('featured', 'created_at')
    ordering = ('-created_at',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        'job_title',
        'company',
        'start_date',
        'end_date',
        'currently_working',
    )
    search_fields = ('job_title', 'company', 'description')
    list_filter = ('currently_working',)
    ordering = ('-start_date',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('is_active',)
    ordering = ('-created_at',)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        'qualification',
        'institution',
        'field_of_study',
        'start_date',
        'end_date',
    )
    search_fields = (
        'qualification',
        'institution',
        'field_of_study',
    )
    list_filter = ('institution',)
    ordering = ('-end_date',)
