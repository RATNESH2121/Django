from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import NewPerson
from .serializers import StudentSerializer

def home(request):
    return HttpResponse("ECommerce HOme")


@api_view(['GET'])
def get_students(request):
    students= NewPerson.objects.all()
    serializer=StudentSerializer(students,many=True)
    print(serializer.data)
    return Response(serializer.data)



@api_view(['GET'])
def get(request,id):
    students= NewPerson.objects.get(id=id)
    serializer=StudentSerializer(students)
    print(serializer.data)
    return Response(serializer.data)



@api_view(['POST'])
def create_students(request):
    student=request.data
    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        print(f"s{student}----saved")
        return Response({'status':'Success'},status=200)
    
    else:
        return Response({'status':'Failed'})
    return Response(serializer.errors)

@api_view(['POST'])
def creates_students(request):
    student=request.data
    serializer = StudentSerializer(data=request.data,many=True)

    if serializer.is_valid():
        serializer.save()
        print(f"s{student}----saved")
        return Response({'status':'Success'},status=200)
    
    else:
        return Response({'status':'Failed'})
    return Response(serializer.errors)


@api_view(['PUT'])
def update_students(request,id):
    student=request.data
    serializer=StudentSerializer(data=request.data)

    
@api_view(['PUT'])
def update_students(request,id):
    student=NewPerson.objects.get(id=id)
    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        print(f"s{student}----saved")
        return Response({'status':'Success'},status=200)
    
    else:
        return Response({'status':'Failed'})
    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_students(request,id):
    student=NewPerson.objects.get(id=id)
    # serializer=StudentSerializer(data=request.data)
    student.delete()
    return Response({"Deleted Successfuly "},status=200)


@api_view(['DELETE'])
def delete_students_g(request, id):

    student = NewPerson.objects.get(id=id)

    serializer = StudentSerializer(student)
    deleted_data = serializer.data

    student.delete()

    return Response(
        {
            "message": "Deleted Successfully",
            "deleted_data": deleted_data
        },
        status=status.HTTP_200_OK
    )
#put - all fielda are required
#patch - not all fielda re requerider 

    
@api_view(['PATCH'])
def update_patch_students(request,id):
    student=NewPerson.objects.get(id=id)
    student_data=request.data
    serializer = StudentSerializer(student,data=request.data,partial=True)

    if serializer.is_valid():
        serializer.save()
        print(f"s{student}----saved")
        return Response({'status':'Success'},status=200)
    
    else:
        return Response({'status':'Failed'})
    return Response(serializer.errors)
