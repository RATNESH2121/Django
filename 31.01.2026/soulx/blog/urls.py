from django.urls import path
from . import views

urlpatterns = [  #defining url path here-----
    path('', views.home,name= 'blog_home'),
]