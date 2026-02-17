from django.shortcuts import render
from django.db.models import Q
# Create your views here.
from django.http import HttpResponse
from . models import Person
from django.http import JsonResponse
def home(request):
    return HttpResponse("DATABSE")


def prep(request):
    persons=Person.objects.all() #return everyhgin from persons 
    for s in persons:
        nm=s.name
        age=s.age
        mail=s.email
        print(nm,age,mail)

    print(persons)
    return HttpResponse('All students')

def json_get(request):
    persons = Person.objects.all() #return query set
    
    data = []

    for s in persons:
        data.append({
            
            "name": s.name,
            "age": s.age,
            "email": s.email
        })

    

    return JsonResponse(data,safe=False)


def json_value(request):
    values=Person.objects.values()
    # get_student_id = Person.objects.get(id=1)
    # print(get_student_id.name)
    # print(get_student_id.age)
    # print(get_student_id.email)
    # print(get_student_id)
    # print(values)
    print(values.query)  

    get_student_age = Person.objects.get(age=45) #used for geting unique id thigns 
    print(get_student_age)
    print(get_student_age.name)
    print(get_student_age.age)
    print(get_student_age.email)
    
    # get_st_by_age=Person.objects.filter(age=45) $give multiple filtered output
    #get_st_by-age=Person.objects.get(age=20,name='ravi',email='ravi2gamil.com) # to ge this specigic user
      # 
    # gt = Person.objects.filter(age__gt=20)
    # print(gt.query)
    
    # s=Person.objects.filter(name__icontains='to') #ignire cases give the all naem 
    # print(s)  

    # oror = Person.objects.filter(Person.objects.filter(Q(age__gt=20) | Q(name_icontains="to")))
    oror = Person.objects.filter(Q(age__gt=20) | Q(name__icontains="to"))
    Person.objects.create(name="Ratn",age=25,email="ratn@gmail.com"
                          )
    print(oror)
    return HttpResponse("All students")

#Get - return object
#filert- return quert

