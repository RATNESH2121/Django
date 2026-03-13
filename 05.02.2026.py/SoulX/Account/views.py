from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .forms import SignupForms, LoginForm

# Create your views here.

def home(request):
    return render(request, 'account/home.html')

def signup(request): 
    if request.method == 'POST': #POST
        form = SignupForms(request.POST)
        if form.is_valid():
            user = form.save(commit=False) #not saving data ,creaing an ovject
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login_view')
    else: #GET
        form = SignupForms()
    return render(request,  'account/signup.html', {'form': form}) #retuern form 
#we are get tht forma s GET and when form rendered we are send ign the data as POST request . 
def login_view(request): 
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid(): #checking field value
            # username = form.cleaned_data['username'] -- we aer using this loign in form alreadt 
            # password = form.cleaned_data['password']
            # user = authenticate(request, username=username, password=password)
            
            login(request, form.user) #chjecking session timing for how much time it is loign to browser
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'account/login.html', {'form': form})

def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect('login_view')
    return redirect('home')