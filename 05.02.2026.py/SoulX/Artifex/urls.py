from django.urls import path
from . import views
from .views import Employee
urlpatterns = [
    path('', views.home, name='artifex_home'),   # default home page
    path('index/', views.index, name='index'),
    path('index2/', views.index2, name='index2'),
    path('index3/', views.index3, name='index3'),
    
    path('index0/', views.index0, name='index0'),
    # path('index2/', views.index2, name='index2'),
    path('base1/',views.base1,name='base1'),
    path('navbar/',views.navbar,name='navbar'),
    #app2
    path('base2/',views.base2,name='base2'),
    path('homes/',views.homes,name='homes'),
    path('nav/',views.nav,name='nav'),
    path('footer/',views.footer,name='footer'),
    path('index3/',views.index3,name='index3'),
    path('students/<str:id>/',views.students,name='students'),
    path('employee/<slug:slug>/',views.employee,name='employee'),
]


#slug: book-12-15'
# 'slug: Value'