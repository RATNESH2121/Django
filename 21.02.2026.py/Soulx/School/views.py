from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student, Course


# ----------------------------
# HOME
# ----------------------------
def home(request):
    return HttpResponse("HOME of SCHOOL")



@api_view(['POST'])
def create_course(request):
    data = request.data

    course = Course.objects.create(
        name=data.get('name')
    )

    return Response({
        "message": "Course Added",
        "id": course.id
    })



@api_view(['GET'])
def get_courses(request):
    courses = Course.objects.all().values()
    return Response(courses)



@api_view(['POST'])
def create_student(request):
    data = request.data

    student = Student.objects.create(
        name=data.get('name'),
        age=data.get('age')
    )

    student.courses.set(data.get('courses', []))

    return Response({
        "message": "Student Added",
        "id": student.id
    })



@api_view(['GET'])
def get_students(request):
    students = Student.objects.all()

    data = []
    for s in students:
        data.append({
            "id": s.id,
            "name": s.name,
            "age": s.age,
            "courses": list(s.courses.values())
        })

    return Response(data)



@api_view(['GET'])
def get_student(request, pk):
    student = Student.objects.get(id=pk)

    return Response({
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "courses": list(student.courses.values())
    })



@api_view(['PATCH'])
def update_student(request, pk):
    data = request.data

    student = Student.objects.get(id=pk)

    student.name = data.get('name')
    student.age = data.get('age')
    student.save()

    student.courses.set(data.get('courses', []))
    course_id = data.get('courses',None)
    return Response({
        "message": "Student Updated"
    })





@api_view(['DELETE'])
def delete_student(request, pk):
    student = Student.objects.get(id=pk)
    student.delete()

    return Response({
        "message": "Student Deleted"
    })