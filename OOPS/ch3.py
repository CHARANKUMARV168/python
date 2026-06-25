 # multiple inheritance : father & mother > son
''' the child class inherits the characters from two or more parent classes'''
class Flyer:                    # parent class1 : teacje sto fly 
    def fly(self):
        print("I can fly")

class Swimmer:                  # parent class2 : teaches to swim 
    def swim(self):
        print("I can swim")

class Duck(Flyer, Swimmer):     # child class : learns both how to fly and swim 
    pass                        # pass keyword : null statement : when no actoion is needed to be performed

# Usage
duck = Duck()
duck.fly()
duck.swim()

