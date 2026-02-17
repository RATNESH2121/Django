from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='products'),
    path('students/', views.get_students, name='get_students'),
    path('get/<int:id>/', views.get, name='get_students'),
    path('create/', views.create_students, name='get_students'),
    path('creates/', views.creates_students, name='get_students'),
    path('update/<int:id>/', views.update_students, name='get_students'),
    path('delete/<int:id>/', views.delete_students, name='get_students'),
    path('deleteg/<int:id>/', views.delete_students_g, name='get_students'),
    path('deletep/<int:id>/', views.update_patch_students, name='get_students'),
]