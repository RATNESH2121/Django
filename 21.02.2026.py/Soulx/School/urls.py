from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Course URLs
    path('course/create/', views.create_course, name='create_course'),
    path('course/get/', views.get_courses, name='get_courses'),

    # Student URLs
    path('student/create/', views.create_student, name='create_student'),
    path('student/get/', views.get_students, name='get_students'),
    path('student/get/<int:pk>/', views.get_student, name='get_student'),
    path('student/update/<int:pk>/', views.update_student, name='update_student'),
    path('student/delete/<int:pk>/', views.delete_student, name='delete_student'),
]