from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
from .models import Ecommerce
def home(request):  # when called home it 
    return HttpResponse("Hello World from LAPTOP")


def add_product(request):
    if request.method=="POST":
        Ecommerce.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            quantity=request.POST['quantity'],
        )
    return render(request,'laptop/create.html')

