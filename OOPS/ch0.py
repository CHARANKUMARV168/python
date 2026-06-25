'''
chapter 0 : introduction to oops in python

why oops : OOPs is a way of organizing code that uses objects and classes to represent 
real-world entities and their behavior. In OOPs, object has attributes thing that 
has specific data and can perform certain actions using methods.

OOPs Concepts in Python :
01.Class 
02.Objects 
03.Polymorphism 
04.Encapsulation 
05.Inheritance 
06.Data Abstraction 

01.class : A class is a collection of objects.Classes are blueprints for creating objects. 
A class defines a set of attributes and methods that the created objects (instances) can have.
Some points on Python class:  
a)Classes are created by keyword class.
b)Attributes are the variables that belong to a class.
c)Attributes are always public and can be accessed using the dot (.) operator. Example: Myclass.Myattribute
'''

class Dog:
    species = "Canine"                 # Class attribute

    def __init__(self, name, age):
        self.name = name              # Instance attribute
        self.age = age                # Instance attribute

'''
Explanation:
class Dog: Defines a class named Dog.
species: A class attribute shared by all instances of the class.
__init__ method: Initializes the name and age attributes when a new object is created

'''
# pas statement : used to define an empty clas w/o raising an error
class Cat:
    pass
print(Cat)