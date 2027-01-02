#self
class student:
    def set_name(self,name):
        self.name=name

    def display_name(self):
        print("Name:",self.name)

s1=student()
s2=student()

s1.set_name("Jasmit")
s2.set_name("Bumrah")

s1.display_name()
s2.display_name()

#working of methods in inheritance

class animal:
    def eat(self):
        print("Animal is Eating...")

class dog(animal):
    def bark(self):
        print("Dog is Barking...")

d1=dog()

d1.bark()
d1.eat()    

#class attributes
class student:
    college="Lovely Professional University"

    def display(self):
        print("College:",student.college)

s1=student()
s1.display()

#instance attributes
class student:
    def set_name(self,name):
        self.name=name

s1=student()
s2=student()

s1.set_name("Jasmit")
s2.set_name("Bumrah")

print("Name of Student 1:",s1.name)
print("Name of Student 2:",s2.name)

#without constructor

class student:
    def set_data(self,name,age):
        self.name=name
        self.age=age

s1=student()

s1.set_data("Jasmit",21)
print("Name:",s1.name)
print("Age:",s1.age)

#with constructor

class student:  
    def __init__(self,name,age):  
        self.name=name  
        self.age=age

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

s1=student("Jasmit",21)
s1.display()

#public attributes

class student:
    def __init__(self):
        self.name="Jasmit"

s1=student()
print(s1.name)

#protected attributes

class student:
    def __init__(self):
        self._name="Jasmit" 

    def display(self):
        print(self._name)

class child(student):
    def show(self):
        print(self._name)

s1=student()
s1.display()

s2=child()
s2.show()

print(s1._name)  # Accessing protected attribute from outside the class (not recommended)

#private attributes

class student:
    def __init__(self):
        self.__name="Jasmit" 

    def display(self):
        print(self.__name)

s1=student()
s1.display()
print(s1._student__name)  # Accessing private attribute using name mangling (not recommended) 

#SINGLE INHERITANCE

class animal:
    def eat(self):
        print("Animal is Eating...")

class dog(animal):
    def bark(self):
        print("Dog is Barking...")

d = dog()
d.eat()
d.bark()

#MULTIPLE INHERITANCE

class father:
    def skill1(self):
        print("Gardening, Programming")
        
class mother:
    def skill2(self):
        print("Cooking, Cleaning")

class child(father, mother):
    def skill3(self):
        print("Playing, Studying")

c1 = child()

c1.skill1()
c1.skill2()
c1.skill3() 

#MULTILEVEL INHERITANCE

class grandparent:
    def property(self):
        print("Grandparent Property")

class parent(grandparent):
    def car(self):
        print("Parent's Car")

class son(parent):
    def bike(self):
        print("Son's Bike")

s1 = son()
s1.property()
s1.car()
s1.bike()

#HIERARCHICAL INHERITANCE

class animal:
    def eat(self):
        print("Animal is Eating...")

class dog(animal):
    def bark(self):
        print("Dog is Barking...")

class cat(animal):
    def meow(self):
        print("Cat is Meowing...")

d = dog()
c = cat()

d.eat()
d.bark()
c.eat()
c.meow()


jasmit