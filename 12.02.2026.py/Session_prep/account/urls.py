
from django.urls import path
from . import views

urlpatterns = [
    path('b/', views.home,name='home'),   # default home page
    
]