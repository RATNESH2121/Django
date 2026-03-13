from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),
    path('create/', views.create_employees),
    path('employees/<int:id>/', views.get_employees),
    path('update/<int:id>/', views.update_employees),
    path('delete/<int:id>/', views.delete_employees),
]
