# overriding the conept of inheritance
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):     
    def speak(self):
        print("Dog barks")

class Cat(Animal):          # cat and dog methods overerrides the method of parent speak class
    def speak(self):
        print("Cat meows")

# Usage
a = Animal()
d = Dog()
c = Cat()

a.speak()   # Output: Animal speaks
d.speak()   # Output: Dog barks
c.speak()   # Output: Cat meows
