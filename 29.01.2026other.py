#inheritance
#new classes based on thge existing classes
import math
class Animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"
    
    def make_sound(self):
        """Generic sound - to be overridden by subclasses."""
        return f"{self.name} makes a sound"
class Flyable:
    """Mixin class for flying ability."""

    def fly(self):
        """Flying behavior."""
        return f"{self.name} is flying in the sky"


class Swimmable:
    """Mixin class for swimming ability."""

    def swim(self):
        """Swimming behavior."""
        return f"{self.name} is swimming in water"



class Bird(Animal, Flyable):
    """Bird can fly (multiple inheritance)."""

    def __init__(self, name, wing_span):
        """Initialize bird."""
        super().__init__(name, species="Bird")
        self.wing_span = wing_span

    def make_sound(self):
        """Override with bird sound."""
        return f"{self.name} chirps: Chirp chirp!"    
class Dog(Animal):
    def __init__(self,name, breed):
        super().__init__(name,species = 'Dog')
        self.breed = breed

    def make_sound(self):
        return f"{self.name} barks: Woof Woof"
    
class Cat(Animal):
    def __init__(self,name,breed):
        super().__init__(name,species = 'Dog')
        self.breed = breed
    
class Vehicle:
    def __init__(self,brand: str,model:str):
        self.brand = brand
        self.model = model
    def start_engine(self):
        return f"the {self.brand} {self.model} engine is now running"
    def mileage(self,fuel):
        return f'{self.brand} {self.model} gives {100/fuel:.2f} mileage'
class Car(Vehicle):
    def __init__(self,num_doors: int, brand,model):
        super().__init__(brand,model)
        self.num_doors = num_doors
    def trunk_open(self):
        return f'trunk is open'


class Bike(Vehicle):
    def __init__(self,has_sidecar: bool , brand, model):
        super().__init__(brand,model)
        self.has_sidecar = has_sidecar
    def pop_wheelie(self):
        return f'the bike is doing a wheelie'
class D:
    def __init__(self):
        super().__init__()
        print('D class')    
class A(D):
    def __init__(self):
        super().__init__()
        print('A class')
    def method_A(self) :
        print (f"method of A class")
class B:
    def __init__(self):
        super().__init__()
        print('B class')
    def method_B (self):
        print (f"method of B class")
class C(A, B) :
    def __init__(self):
        super().__init__()
        print('C class')
    def method_C(self):
        print (f"method of C class")





class Shape:
    def __init__(self,name):
        self.name = name
    def area(self):
        raise(ValueError)
    def perimeter(self):
        raise(ValueError)
class Rectangle(Shape):
    def __init__(self,width, height):
        super().__init__(name = "Rectangle")
        self.width = width
        self.height = height
    def area(self):
        return f'area of the given rectangle is {self.width*self.height} squared units'
    def perimeter(self):
        return f'perimeter of the given rectangle is {2*(self.height+self.width)} units '
class Circle(Shape):
    def __init__(self, radius):
        super().__init__(name = 'Circle')
        self.radius = radius
    def area(self):
        return f'area of the given circle is {math.pi*self.radius*self.radius:.2f} squared units'
    def perimeter(self):
        return f'circumference of the given circle is {2*math.pi*self.radius:.2f} units'
class Triangle(Shape):
    def __init__(self, sideA,sideB,sideC):
        super().__init__(name = 'Triangle')
        self.sideA = sideA
        self.sideB = sideB
        self.sideC = sideC
    def area(self):
        s = self.sideA+self.sideB+self.sideC/2
        return f'area of the given triangle is {math.sqrt(s*(s-self.sideA)*(s-self.sideB)*(s-self.sideC)):.2f} squared units'
    def perimeter(self):
        return f'perimeter of the given triangle is {self.sideA + self.sideB+ self.sideC} units'
    
r = Rectangle(10,12)
c = Circle(21)
t = Triangle(12,13,14)
s = [r,c,t]
for x in s:
    print(x.area())
    print(x.perimeter())
# d1 = Dog('Buddy',"Golden Retriever")
# c1 = Cat('Zoro','Persian')
# print(d1.make_sound())
# print(d1.eat())
# print(d1.sleep())
# print(c1.sleep())