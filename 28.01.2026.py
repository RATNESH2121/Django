# class Student:
#     def __init__(self,name,age,email,contact):
#         self.name=name
#         self.age=age
#         self.email=email
#         self.contact=contact
    
#     def display(self):
#         return f"name is {self.name} {self.age} {self.email} {self.contact}"
    
#     def update(self,newage):
#             self.age=newage
#     def check(self,age):
#         #  if(self.age>15):
#         #       return true
#         return self.age>15
         
#     def is_adult(self,age):
#          if int(self.age)>=18: #it means self mean the current objeft that os s1.age
#               return True
#          else:
#               return False
#     @staticmethod #defining tha dd is static metjod its only for eadbality 
#     def add(a,b):
#          return a+b

# s1= Student('Ratnesh','23','ratnesh@gmail.com',8002599534) # 23 can be string worok as it is# s1 means teh self only 
# print(s1.display())
# s1.update(27)
# print(s1.display())
# print(s1.check(30))
# print(s1.is_adult(24))
# print(s1.add(1,2))
# print(Student.add(23,5))
# #till now we are using instane like makign s1 now if i wan tth euse function wtoout using isntance without refernce lke-
# #thesea lla re instance method - which need objects - we are manupulatinfo or wokring with instance of the class 
# #static method - -no self needed it will take  normal paramter like ading a,b no self needed 
# #static method not depends on the class data or object its like sepeatte function in class we passsing alues in it . 
# #inside class, but independent of object
# #we are needed to make it inside class , to associate teh method of the same class...so student thing functions in same calss. it made for 
# #outside functin then we loosed 

# class Bankaccount:
#     def __init__(self,name,age,balance):
#         self.name=name
#         self.age=age
#         self.balance=balance
#     def display(self):
#         return f"THE account holder is : {self.name} {self.age} {self.balance}"
#     def checkbalance(self,balance):
#         return balance

#     def credit(self,credit):
#         balance = self.balance+credit
#         return balance
    
#     def debited(self,debit):
#         if(debit>balance):
#             return False
#         balance = balance-debit
#         return balance
    
#     # def display(self):
#     #     return f"THE account holder is : {self.name} {self.age} {self.balance}"
    
    
# b1 = Bankaccount('Ratnesh',23,10000)
# print(b1.display())
# print(b1.credit(500))
# print(b1.debited(300))
# print(b1.display())



# class SBI:
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance

#     def deposit(self,amount):
#         self.balance=self.balance+amount
#         return self.balance
    
#     def withdraw(self,amount):
#         if(amount>self.balance):
#             return f"Insuffiecent balance"
#         self.balance=self.balance-amount
#         return self.balance
    
#     def show_balance(self):
#         return self.balance
    
#     @staticmethod
#     def si(p,i,r):
#         return p*i*r
    
    


# a1= SBI("Ratnesh",1000)
# a1.deposit(200)
# a1.withdraw(500)
# print(a1.show_balance())

# class Car:

#     #class attribute - shared by all cars

#     wheel =4
#     total_cars=0

#     def __init__(self,brand,model,color):
#         self.brand=brand
#         self.model=model
#         self.color=color
#         self.total_cars +=1 #Car.total_cars
#     def description(self):
#         return f"{self.color} {self.brand} {self.model} {self.total_cars}"

# #cls is key wrod we can use anty9ing to access sthe same clasxs in which it have been intialze
#     @classmethod
#     def get_total_cars(cls):
#         return cls.total_cars
    
    
#     # def updatewheel(self,newwheel):
#     #     self.wheel = newwheel
#     #     return self.wheel
#     #we are inside calss doing anyting comes underst classmethod we write@classmethod onl;y for 
#     @classmethod  #this class cls is using th refernfce of the class named not the avytal data but the self uses the actual datat defined in teh boejct 
#     def update(cls,newwheel):
#         cls.wheel =newwheel
#         return cls.wheel
        
#     #class methoid , class attribute 

# c1 = Car("Audi",'v8',"red")
# print(c1.description())
# print(Car.get_total_cars())
# # print(c1.updatewheel(7))
# print(Car.update(7))
# #https://chatgpt.com/c/6979a1fe-fed0-8322-a427-d610ffa92f72



# class Student:
#     institute_name="LPU"
#     total_s=0
#     def __init__(self,name,age,course):
#         self.name=name
#         self.age=age
#         self.course=course
#         Student.total_s +=1   #self here if used create instanc ebarliable not updat ethe real valyue

#     def display(self):
#         return f"{self.name} {self.age}{self.course}"
    
#     # def total(self):
#     #     return self.total_s
#     @classmethod
#     def total(cls):
#         return cls.total_s
    

#     @classmethod
#     def updateI(cls, newname):
#         cls.institute_name = newname
#         return cls.institute_name

    # def updateI(self,newname):
    #     self.institute_name=newname
    #     return self.institute_name


# s1 = Student("ratnesh",23,'BTECH')
# s2 = Student("ratnesh",23,'BTECH')
# print(s1.display())
# print(s1.total())
# print(Student.updateI("VIT"))
#YES, we should use a @classmethod to update a class attribute.
        

#Encapsulation
# public - 
# protected- _
# private - 

# class Student:
#     def __init__(self,name,age):
#         self._name=name
#         self.__age=age

#     def getAge(self):
#         return self.__age

#     def setAge(self):
#         return self.
# s1 = Student('A',21)

# print(s1._name)
# print(s1._age)

#private uee lleast nromaly public and protected mostly used

#property decorator 

# class Students:

#     def __init__(self, name, age):
#         self._name = name #private
#         self.__age = age #protected

#     # getter function
#     @property
#     def getAge(self):
#         return self.__age

#     @getAge.setter
#     def setAge(self, new_age):
#         self.__age = new_age


# s1 = Students('A', 19)
# print(s1._name)
# # print(s1.__age)
# print(s1.getAge, 'old age')
# s1.setAge = 18
# print(s1.getAge, 'new age')



class Student:
    def __init__(self,__name,__marks):
        self.__name=__name
        self.__marks=__marks

    @property
    def getmarks(self):
        return self.__getmarks

    @getmarks.setter
    def setmarks(self,value):
        if(value>100 or value<0):
            print("Invalid marks")
        self.__marks=value
        return self.__marks
    



s1 = Student("Ratnesh",100)
print(s1.__name)