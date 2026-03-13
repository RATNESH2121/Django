#Inheritence - allow us to create new class based on existing class we can inherite things from parent ot chold

class Animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species

    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"



class Dog(Animal):
    def __init__(self,name,species,breed):
        super().__init__(name,species) #help to inherit properly of parent class
        self.breed=breed
        self.name=name
        self.species=species

#So every Dog automatically:

# has name

# has species

# has eat()

# has sleep()
#     def make_sound(self):
#         return f"{self.name} barks: Woof"
    

# class Cat(Animal):
#     def __init__(self,name,type,species,color):
#         super().__init__(name,species) #super is just help to call the parent class  super is lets say animal , init is calling the value
#         self.type=type
#         self.name=name
#         self.color=color

#     def make_sound(self):
#         return f"{self.name} meow"

# # d1 = Dog("Buddy","Golden Retriever","W")
# d1 = Dog("Buddys","Dogs","Golden Retriever")
# print(d1.make_sound())
# print(d1.eat())
# print(d1.sleep())

# c1 = Cat("Cat1","German","no","black")
# print(c1.make_sound())
# print(c1.eat())


class vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model


    def start_engine(self):
        return f"The {self.brand} {self.model} enigne is now running"
    

class Car(vehicle):
    def __init__(self,brand,model,num_doors):
        super().__init__(brand,model)
        # self.brand=brand
        # self.model=model
        self.num_doors=num_doors


    def open_trunk(self):
        return f"Trunk is open"
    
class Bike(vehicle):
    def __init__(self,brand,model,has_sidecar=True):
        super().__init__(brand,model)
        # self.brand=brand
        # self.model=model
        self.has_sidecars= has_sidecar

    def pop_wheelie(self):
        # return f"The bike {self.brand} {self.model}  is doing a wheelie {self.has_sidecar}"  
        return f"The bike {self.brand} {self.model} {self.has_sidecars} is doing a wheelie "  
    
Car1 = Car("Maruti","Suzuki","5")
print(Car1.open_trunk())
print(Car1.start_engine())

# Bike1 = Bike("Rf","Java",)
Bike1 = Bike("royal","Continatal")
print(Bike1.pop_wheelie())


#Multiple inheritenc 
#method resolutiono order - MRO = the order in which Python searches for method
#class C(A, B)  # A searched first

# Multiple Inheritance 


# class Animal:
#     """Base class representing a generic animal."""

#     def __init__(self, name, species):
#         """Initialize animal."""
#         self.name = name
#         self.species = species

#     def eat(self):
#         """All animals eat."""
#         return f"{self.name} is eating"

#     def sleep(self):
#         """All animals sleep."""
#         return f"{self.name} is sleeping"

#     def make_sound(self):
#         """Generic sound - to be overridden by subclasses."""
#         return f"{self.name} makes a sound"


# class Flyable:
#     """Mixin class for flying ability."""

#     def fly(self):
#         """Flying behavior."""
#         return f"{self.name} is flying in the sky"


# class Swimmable:
#     """Mixin class for swimming ability."""

#     def swim(self):
#         """Swimming behavior."""
#         return f"{self.name} is swimming in water"



# class Bird(Animal, Flyable):
#     """Bird can fly (multiple inheritance)."""

#     def __init__(self, name, wing_span):
#         """Initialize bird."""
#         super().__init__(name, species="Bird")
#         self.wing_span = wing_span

#     def make_sound(self):
#         """Override with bird sound."""
#         return f"{self.name} chirps: Chirp chirp!"
    
# b1 = Bird(Animal,)

    
#Multilevel inheritencen 

class A:
    def __init__(self):
        
        print('A class')
        super().__init__() #this will call B  

    def method_A(self):
        print(f"method A class")

class B:
    def __init__(self):
        print('B class')
    def method_B(self):
        print(f"method of B class")

class C(A,B):
    def __init__(self):
        super().__init__() #Calls A resulasiton oreder left to right A called first get executed
        print('C class') #to call b we need to call b at a . primarliy it will calla 
    
    def method_C(self):
        print("method od c ")

        #resultion order -> C->A->B to access a we need to go from a adn to acces b we need to acces thorugh A

#this is only constructor calling .. 
        
    
c =C()
print(A.mro())