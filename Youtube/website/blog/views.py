from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse("HOME")


def index(request):
    return render(request,'app1/index.html')

subjects = [
    {"name": "Mathematics", "marks": 87, "total": 100},
    {"name": "Physics", "marks": 82, "total": 100},
    {"name": "Chemistry", "marks": 60, "total": 100},
    {"name": "Computer Science", "marks": 95, "total": 100},
    {"name": "English", "marks": 86, "total": 100}
]


def sub(request):
    context = {
        'subjects':subjects
    }
    return render(request,'app1/sub.html',context)