
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='Ratnesh'),   # default home page
    # path('profile', views.profile, name='profile'),   # default home page
    path('index/', views.index, name='index'),
  
]


