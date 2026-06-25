# polymorphism 

'''
allows methods to have same name but different implementation . types of polymorphism are :

1. Compile time polymorphism : method/operator overloading : 
polymorphism is determined during the compilation of the program.
It allows methods or operators with the same name to behave differently 
based on their input parameters or usage.   

2. Run time polymorphism : method overriding :
polymorphism is determined during the runtime of the program.
this type of polymorphism oocurs which the child class has its own meimplemetation for a 
method which is already defined in the parent class.
i.e the parent class has different method definition and 
the child class has different one but thy both have the same name 

overloading : the concept where there are two or more methods have same name
* differ in papameters and return type and implementation

overriding : the concept of inheritance 
* where the child class has its own implementation of a method
for the method which is already defined in the parent class
* thy have the same name and same parameter list 

'''
# method overloading : compile time polymorphism

def add(a : float, b : float)-> float:
    return a + b

def _(a: int, b: int)-> int:
    return a + b

def _(a: str, b: str)-> str:
    return a + b

# Usage
print(add(2, 3))               # Integer addition
print(add(2.5, 3.1))           # Float addition
print(add("Hi ", "there"))     # String concatenation
