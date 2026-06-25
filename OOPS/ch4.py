# mulitilevel inheritance : or chain inheritance : father > son > grandson
"""
the inheriance continues from one level to another 
whre the child class of one class becomes the parent class of another 

"""

class Animal:                             # 1st gen ; the superior class that passes the traits to the next gen
    def sound(self):
        print("Animal makes the sound ")

class Dog(Animal):                        # 2nd gen : inherits the characteristic from the 1st gen
    def bark(self):
        print("Dog barks")

class Puppy(Dog):                        # 3rd gen : has both the charcterstic from the 2nd and the 1st gen
    def weep(self):
        print("Puppy weeps")

# object that is created for the class puppy 
obj = Puppy()
obj.sound()
obj.bark()
obj.weep()
