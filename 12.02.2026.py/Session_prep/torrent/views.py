from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# from .models import Student
def home(request):  # when called home it 
    return HttpResponse("Hello World SEssion")


def set_session(request):
    request.session['username']='001Ratnesh'
    request.session['lastname']='soulx'
    # set_cookie_age=300
    request.session.set_expiry(20) 

    return HttpResponse("session is set sucly.")


def get_session(request):
    username=request.session.get('username')
    lastname=request.session.get('lastname')
    print(username,lastname)
    return HttpResponse(f"{username} and {lastname}")


def delete_session(request):
    # if 'lastname' in request.session:
    del request.session['lastname']
    print(request.session.keys())
    return HttpResponse("Lastname deleted")

def remove_session(request):
    request.session.flush()
    # print(request.session.keys())
    return HttpResponse("REmoved sessino")



from django.contrib.sessions.backends.db import SessionStore


def check_session(request):
    # get_expiry_age() returns the number of seconds until the session expires
    return HttpResponse(f"Session Time Remaining: {request.session.get_expiry_age()} seconds")


def clean_expired(request):
    SessionStore.clear_expired()
    return HttpResponse("Expired sessions cleaned from database.")


def set_cookies(request):
    response = HttpResponse("Cookies have been SET")
    response.set_cookie('name', 'Ratnesh')
    response.set_cookie('lastname', 'Kumar')
    return response


def get_cookies(request):
    name = request.COOKIES.get('name')
    lastname = request.COOKIES.get('lastname')
    return HttpResponse(f"Name: {name}, LastName: {lastname}")


def delete_cookies(request):
    response = HttpResponse("Cookies DELETED Successfully")
    response.delete_cookie('name')
    response.delete_cookie('lastname')
    return response