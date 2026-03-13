from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('createT/',views.create_teacher),
    path('createS/',views.create_student),
    path('createSs/',views.create_students),
    path('getS/<int:id>/',views.get_students),
        
]