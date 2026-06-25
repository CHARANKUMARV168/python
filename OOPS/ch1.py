# objects in python
'''
* each data type is identified as object in python 
* An Object is an instance of a Class. It represents a specific implementation of the class and holds its own data. An object consists of:
>> State: It is represented by the attributes and reflects the properties of an object.
>> Behavior: It is represented by the methods of an object and reflects the response of an object to other objects.
>> Identity: It gives a unique name to an object and enables one object to interact with other objects.

'''
class Dog:
    species = "Canine"  # Class attribute

    # consider this to be a constructor(default) which initializes the object
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age  # Instance attribute
    
    def bark(self):
        return "Woof!"

# Creating an object(instance) of the Dog class :
# syntax : object_name = ClassName(arguments)
dog1 = Dog("Buddy", 3)
#dog2 = Dog()

# accessing the attributes of the class :

print(dog1.name) 
print(dog1.species)
print(dog1.bark())
'''
explanation for the above eg :
dog1 = Dog("Buddy", 3): Creates an object of the Dog class with name as "Buddy" and age as 3.
dog1.name : Accesses the instance attribute name of the dog1 object.
dog1.species : Accesses the class attribute species of the dog1 object.

self parameter : reference to the current instance of the class. 
It is used to access(/assign) variables(both attributes and methods)that belong to the class.

'''
class cat :
    species1 = "lion"
    species2 = "tiger"
    species3 = "cheetah"

    def __init__(self, name, age):
        self.name = name          # instance attribute
        self.age = age            # instance attribute
        self.species = cat.species1
        self.species1 = cat.species2
        self.species2 = cat.species3

# Creating an object(instance) of the cat class
cat1 = cat("Tom", 5)
print (cat1.name, cat1.age)
print(cat.species1)

'''
init method : automatically called in python when an obj is created 
it is used to initialize the attributes of the class

class attributes : shared by all the attributes of the class
* defined at class lvl outside of any methods
* thy will have same value unless explicitly overridden in an object
* changing the class attribute will change the value for all instances of the class

instance attributes : unique to each instance of the class
* they are defined within init method 
* each obj(instance)has its own copy of instance var
* they'r values are independent : changing the value of one instance var will not affect the other instance var

'''
# dot operator : used to access the attributes of the class
