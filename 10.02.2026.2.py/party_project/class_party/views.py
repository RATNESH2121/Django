from django.shortcuts import render, redirect
from .models import Student


def create_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            email=request.POST['email'],
        )
        return redirect('student_list')
    return render(request, 'student/create.html')


def student_list(request):
    employees = Student.objects.all()
    return render(request, 'student/list.html', {'employees': employees})


def update_student(request, id):
    emp = Student.objects.get(id=id)
    if request.method == "POST":
        emp.name = request.POST['name']
        emp.age = request.POST['age']
        emp.email = request.POST['email']
        emp.save()
        return redirect('student_list')
    return render(request, 'student/update.html', {'emp': emp})


def delete_student(request, id):
    emp = Student.objects.get(id=id)
    if request.method == "POST":
        emp.delete()
        return redirect('student_list')
    return render(request, 'student/delete.html', {'emp': emp})
