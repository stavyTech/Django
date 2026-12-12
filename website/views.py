
from django.shortcuts import render
from .models import BlogPost, Project, Service, Experience


def home(request):
    return render(request, 'website/index.html')


def about(request):
    return render(request, 'website/about.html')


def contact(request):
    return render(request, 'website/contact.html')


def service(request):
    return render(request, 'website/service.html')


def mywork(request):
    projects = Project.objects.all().order_by('-featured', '-created_at')

    return render(
        request,
        'website/mywork.html',
        {'projects': projects}
    )


def experience(request):
    return render(request, 'website/experience.html')


def blog(request):
    posts = BlogPost.objects.filter(
        status='published'
    ).order_by('-created_at')

    return render(
        request,
        'website/blog.html',
        {'posts': posts}

    )

def service(request):
    services = Service.objects.filter(is_active=True).order_by('-created_at')

    return render(
        request,
        'website/service.html',
        {'services': services}
    )


def experience(request):
    experiences = Experience.objects.all().order_by('-start_date')

    return render(
        request,
        'website/experience.html',
        {'experiences': experiences}
    )