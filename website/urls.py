
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('service/', views.service, name='service'),
    path('mywork/', views.mywork, name='mywork'),
    path('experience/', views.experience, name='experience'),
    path('blog/', views.blog, name='blog'),
]
