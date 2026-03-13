from django.shortcuts import get_object_or_404
from django.http import JsonResponse, HttpResponse
from .models import Employee
from django.views.decorators.csrf import csrf_exempt
import json
@csrf_exempt
def create_employees(request):
    if request.method =="POST":
        data = json.loads(request.body)

        emp=Employee.objects.create(
            name=data['name'],
            age=data['age'],
            email=data['email']
        )
        return JsonResponse({"message": "Employee created","id": emp.id}, status=201)
    return JsonResponse({"error": "Method selection invalid. Please use POST"}, status=405)
    

def get_employees(request, id):
    if request.method == "GET":
        emp = get_object_or_404(Employee, id=id)

        data = {
            "id": emp.id,
            "name": emp.name,
            "age": emp.age,
            "email": emp.email
        }

        return JsonResponse(data)
    
    return JsonResponse({"error": "Method not allowed"}, status=405)

@csrf_exempt
def update_employees(request, id):
    if request.method == "PUT" or request.method == "POST":
        data = json.loads(request.body)
        emp = get_object_or_404(Employee, id=id)
        # emp=json=Employee.objects.get(id=id)
        emp.name = data.get('name', emp.name)
        emp.age = data.get('age', emp.age)
        emp.email = data.get('email', emp.email)
        emp.save()

        return JsonResponse({"message": "Employee updated successfully"})
    
    return JsonResponse({"error": "Method not allowed"}, status=405)
    



@csrf_exempt
def delete_employees(request, id):
    if request.method == "DELETE":
        emp = get_object_or_404(Employee, id=id)
        # emp=Employee.objects.get(id=id)
        emp.delete()
        return JsonResponse({"message": "Employee deleted successfully"})
    
    return JsonResponse({"error": "Method not allowed"}, status=405)
# @csrf_exempt
# def delete_employees(request,id):
#     if request.method=="DELETE":
#         emp=Employee.objects.get(Employee,id=id)
#         emp.delete()

#         return JsonResponse("EMployee deleted succefuly")
    
    # return JsonResponse("Error")
    
# def get_employees(request):
#     if request.method == "GET":
#         employees = list(Employee.objects.values())
#         return JsonResponse(employees, safe=False)
#     return JsonResponse({"error": "Method selection invalid. Please use GET"}, status=405)

def home(request):  #when called home it retwgurns this 
    return HttpResponse("Hello World from EMPlyee")
    
