from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, this is output from Django 🎉")



def index(request):
    return render(request,'index.html')