from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student, Teacher
from rest_framework.permissions import AllowAny

# Create your views here.
from django.http import HttpResponse
#ONE TO MANY ------------------------------------------------------------------------------------------------------
def home(request):
    return HttpResponse("HOME of VIPER")

@api_view(['POST'])
def create_teacher(request):
    data = request.data
    teacher = Teacher.objects.create(
        name=data.get('name'),
        subject =data.get('subject')
    )
    return Response({
    "message": "teacher created successfully",
    "teacher_id": teacher.id
})



# @api_view(['POST'])
# def create_student(request):
#     data=request.data
#     student=Teacher.objects.create(
#         name=data.get('name'),
#         age=data.get('age'),
#         teacher=data.get('teacher')
#     )
#     return Response({"message": "Students created successfully"})

@api_view(['POST'])
def create_student(request):
    data = request.data
    name = data.get('name')
    age = data.get('age')
    teacher_id = data.get('teacher')

    teacher = Teacher.objects.get(id = teacher_id)

    s = Student.objects.create(name = name, age = age, teacher = teacher)

    return Response({'sucess' : 'Student object created', 'id' : f"{s.id}"})



@api_view(['POST'])
def create_students(request):
    data = request.data   # Expecting list of students

    created_ids = []

    for item in data:
        name = item.get('name')
        age = item.get('age')
        teacher_id = item.get('teacher')

        teacher = Teacher.objects.get(id=teacher_id)

        student = Student.objects.create(
            name=name,
            age=age,
            teacher=teacher
        )

        created_ids.append(student.id)

    return Response({
        'success': 'Students created successfully',
        'ids': created_ids
    })




@api_view(['PUT'])
def update_teacher(request, id):
    teacher = Student.objects.get(id=id)
    if request.method == "POST":
        teacher.name = request.POST['name']
        teacher.subject= request.POST['subject']
        # teacher.email = request.POST['email']
        teacher.save()
    return Response("updated")
    

@api_view(['GET'])
def get_students(request, id):
    teacher = Teacher.objects.get(id=id)
    students = teacher.students.all()

    student_data = [student.name for student in students]

    data = {
        "id": teacher.id,
        "name": teacher.name,
        "subject": teacher.subject,
        "no_of_students": len(student_data),
        "students": student_data
    }

    return Response(data)


# @api_view(['GET'])
# def get_teachers(request, id):
#     teacher = Teacher.objects.get(id=id)
#     students = teacher.students.all()

#     student_data = [student.name for student in students]

#     data = {
#         "id": teacher.id,
#         "name": teacher.name,
#         "subject": teacher.subject,
#         "no_of_students": len(student_data),
#         "students": student_data
#     }

#     return Response(data)



