from django.shortcuts import render
from .models import Employee
# Create your views here.
from django.http import HttpResponse

def home(request):  #when called home it returns this 
    return HttpResponse("Hello World from blog artifex-")

def index(request):
    return render(request,'app1/index.html')

def index2(request):
    return render(request,'app1/index2.html')

def index3(request):
    return render(request,'app1/index3.html')
# def index(request):
#     return render(request,'index2.html')

def index0(req):
    return render(req,'app1/index0.html')
def base1(req):
    return render(req,'app1/base1.html')
def navbar(req):
    return render(req,'app1/navbar.html')

# ---------------------------------------------------------------------------------------------------

def base2(req):
    data = {'name': "Ratnesh", 'age': '23'} #we can acces using name also instead of data.name
    return render(req,'app2/base2.html',{"data":data})

def homes(req):
    return render(req,'app2/homes.html')

def nav(req):
    return render(req,'app2/nav.html')

def footer(req):
    return render(req,'app2/footer.html')

def index3(request):
    context = {
        "student_name": "Ratnesh",
        "roll_no": 23,
        "class_name": "BTech CSE",
        "is_passed": True,
        "total_marks": 435,
        "percentage": 87.0,

        # list of subjects with marks
        "subjects": [
            {"name": "Mathematics", "marks": 87, "total": 100},
            {"name": "Physics", "marks": 82, "total": 100},
            {"name": "Chemistry", "marks": 60, "total": 100},
            {"name": "Computer Science", "marks": 95, "total": 100},
            {"name": "English", "marks": 86, "total": 100},
        ],

        "hobbies": ["Reading", "Gaming", "Music"]
    }

    return render(request, "app2/index3.html", context)

def students(request,id):
    return HttpResponse(id)

def employee(request,slug):
    emp=Employee.objects.get(slug=slug)
    return HttpResponse(
        f"Name: {emp.name}, Age: {emp.age},Email: {emp.email}"
    )
