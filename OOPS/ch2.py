# Python Inheritance
'''
Inheritance allows a class (child class) to acquire properties and methods of another class (parent class). 
It supports hierarchical classification and promotes code reuse.

Types of Inheritance:

01.Single Inheritance: A child class inherits from a single parent class.
02.Multiple Inheritance: A child class inherits from more than one parent class.
03.Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another class.
04.Hierarchical Inheritance: Multiple child classes inherit from a single parent class.
05.Hybrid Inheritance: A combination of two or more types of inheritance.

'''

'''
explanation of the used keywords iused in the code
value keyowrd represents : specific value in python : true , false , none
self keyword represents : represents thr instance of the class : essential for accessing the attributes and methods in the class
''' 
'''
lets have a family tree to better understand the inheritance concept

gen 1 : 
gen 2 : 

'''
# single inheritance : asexual reproduction : hydra : hydra > kids 
class Animals:                        # 1st parent class : teaches that animals makes sound
     def sound(self):
        print("animal makes sound");

class Dog(Animals): # child class : inherits the characterstic from the parent class and says the sound made by the dog
    def bark(self):
        print("dog barks");

d = Dog()
d.sound()
d.bark()

    