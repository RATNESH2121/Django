from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='Laptop'),   # default home page
    path('create/', views.add_product, name='create'),   # default home page
    # path('index/', views.index, name='index'),   # default home page
    
]