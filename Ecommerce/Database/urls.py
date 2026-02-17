from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='database'),
    path('get/', views.prep, name='database'),
    path('jsonget/', views.json_get, name='database'),
    path('jsonval/', views.json_value, name='database'),
    # path('get/', views.orem_prep, name='database'),
]