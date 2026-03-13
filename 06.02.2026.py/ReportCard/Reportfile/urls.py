from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='Reportfile'),   # default home page
    path('index/', views.index, name='index'),   # default home page
    
]
