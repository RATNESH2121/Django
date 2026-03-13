
from django.urls import path,include
from . import views
urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.home),
    path('index/', views.index),
    path('sub/', views.sub),
]
