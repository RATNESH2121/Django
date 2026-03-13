from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):  # when called home it 
    return HttpResponse("Hello World from ReportFile")


def index(request):

    
    subjects = [
        {"name": "Mathematics", "marks": 87, "total": 100,},
        {"name": "Physics", "marks": 82, "total": 100},
        {"name": "Chemistry", "marks": 60, "total": 100},
        {"name": "Computer Science", "marks": 95, "total": 100},
        {"name": "English", "marks": 86, "total": 100},
    ]

    
    total_marks = 0
    for sub in subjects:
        total_marks += sub["marks"]

 
    percentage = (total_marks / 500) * 100

    context = {
        "student_name": "Ratnesh",
        "roll_no": 23,
        "class_name": "BTech CSE",
        "is_passed": True,
        "total_marks": total_marks,
        "percentage": percentage,
        "subjects": subjects,
        "hobbies": ["Reading", "Gaming", "Music"],
    }

    
    return render(request, "app1/index.html", context)
