from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from .models import Student, StudentProfile
from rest_framework.permissions import AllowAny

@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def home(request):
    return Response({
        "message": "Soulx API is running!",
        "endpoints": {
            "get_all": "/get/",
            "get_one": "/get/<id>/",
            "create": "/create/",
            "update": "/update/<id>/",
            "delete": "/delete/<id>/"
        }
    })

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def create_student(request):
    try:
        data = request.data
        student = Student.objects.create(
            name=data.get('name'),
            age=data.get('age'),
            email=data.get('email')
        )
        StudentProfile.objects.create(
            student=student,
            bio=data.get('bio', ''),
            address=data.get('address', '')
        )
        return Response({"message": "Student created successfully"}, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=400)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def get_students(request):
    students = Student.objects.all()
    data = []
    for student in students:
        # Check if profile exists to avoid 'RelatedObjectDoesNotExist' crash
        try:
            profile = student.studentprofile
            bio = profile.bio
            address = profile.address
        except Exception:
            bio = ""
            address = ""

        data.append({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "email": student.email,
            "bio": bio,
            "address": address
        })
    return Response(data)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def get_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    try:
        profile = student.studentprofile
        bio = profile.bio
        address = profile.address
    except Exception:
        bio = ""
        address = ""

    data = {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "email": student.email,
        "bio": bio,
        "address": address
    }
    return Response(data)

@api_view(['PUT'])
@authentication_classes([])
@permission_classes([AllowAny])
def update_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    data = request.data
    student.name = data.get('name', student.name)
    student.age = data.get('age', student.age)
    student.email = data.get('email', student.email)
    student.save()

    # Safely update or create profile
    profile, created = StudentProfile.objects.get_or_create(student=student)
    profile.bio = data.get('bio', profile.bio)
    profile.address = data.get('address', profile.address)
    profile.save()

    return Response({"message": "Student updated successfully"})


@api_view(['DELETE'])
@authentication_classes([])
@permission_classes([AllowAny])
def delete_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    student.delete()
    return Response({"message": "Student deleted successfully"})
