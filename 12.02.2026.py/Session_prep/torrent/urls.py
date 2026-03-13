from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,),   # default home page
    path('set/', views.set_session,name="setSession"),   # default home page
    path('get/', views.get_session,name="getSession"),   # default home page
    path('delete/', views.delete_session,name="getSession"),   # default home page
    path('remove/', views.remove_session,name="getSession"),   # default home page
    path('age/', views.check_session,name="getSession"),   # default home page
    path('clean/', views.clean_expired,name="getSession"),   # default home page
    path('setcookie/', views.set_cookies,name="getSession"),   # default home page
    path('getcookie/', views.get_cookies,name="getSession"),   # default home page
    # path('setcookie/', views.get_cookies,name="getSession"),   # default home page
    path('delcookie/', views.delete_cookies,name="getSession"),   # default home page
    
    
]