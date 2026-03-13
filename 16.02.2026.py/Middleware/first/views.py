from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("HOME of middleware")


def firstmw(request):
    return HttpResponse("First view executed")