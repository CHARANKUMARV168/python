# python encapsulation 
'''
Encapsulation : the bundling of data (attributes) and methods (functions) that operate on that data into a single unit, typically a class. 
* It restricts direct access to some of an object's components and can prevent the accidental modification of data. 
* Encapsulation helps in maintaining the integrity of the data and provides a clear interface for interacting with the object.
* A class is an example of encapsulation as it encapsulates all  the data that is member functions, variables, etc.

01 public : var : scope : everywhere
02 private : _var : scope : within the class and subclasses
03 protected : _ _ var : scope : class only 
''' 
# Public Encapsulation (Default in Python)
class Car:
    def __init__(self):
        self.speed = 100  # public variable

    def display(self):
        print("Speed:", self.speed)

c = Car()
c.display()
print(c.speed)  # Accessible

# Protected Encapsulation (Using Single Underscore _)
class Car:
    def __init__(self):
        self._speed = 120  # protected variable

    def display(self):
        print("Speed:", self._speed)

class SportsCar(Car):
    def boost(self):
        self._speed += 30

sc = SportsCar()
sc.boost()
sc.display()
print(sc._speed)  # Technically accessible, but discouraged

