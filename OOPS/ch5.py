# Hierarchical Inheritance : cats > lion = tiger = cheetah 
'''
allows all the child classes to inherit characters from a single parent class
'''
class Cats:
    def sound(self):
        print("Animal sound")

class lion(Cats):
    def bark(self):
        print("lion roars")

class tiger(Cats):
    def meow(self):
        print("tigers grawls")

# Usage
l = lion()
l.sound()
l.bark()

c = tiger()
c.sound()
c.meow()

