#FUNCTIONNS AND RECURSIONS
#01.functions intro
#02.types of functions
#03.function case : recursion
#04.return type of function
'''
# function synatax:
# def function_name(parameters):
#     function body
#     return starement

def func1(n):            # n -> n is parameter which passess value into function and gets its value from the args
    print("hello\n"*n);  # usage of parameter
func1(1);                # 4 -> argument that is being passed to func 

# default parameter value assigment

def func2(n = 4):
    print("hello\n"*n);
func2(3);

# n gets a default value of 4 when no argment is passed
# when a integer value ( argument) is passed then default parameter is ignored .


#types of functions in python
# 01. Built-in functions : eg : print(), input(), type(), id(), len(), range(),sum(),sort() etc
# 02. User-defined functions : eg : def func1(n) ...
# 03. Anonymous functions : eg : square = lambda x : x*x

# 03.anonymous function : function that has no name 
# they are created using "lambda" keyword and commonly kown as lambda functions
# LIMITATIONS:
# thy can have only expression unlike regular one
# make debugging easier

# syntax : 
# lambda arguments: single line code 

square = lambda y : x * x
# breakdown:
# square : acts as a var having a unnamed function ; where the var acts the function name 
# = : assigment opeartor assigns the lambda func resultant value to the var
# lambda : the keyword declares a function
# y : parameter : that recevies the argument
# x * x : operation performed by the lambda func
print(square(5));
print(square(10));

add = lambda a,b : a+b
print(add(3,4));
print(add(5,4));

#recursion : function which calls itself 

def fact(n) :
    if n == 0 or n == 1 :
         return 1;
    else :
         return n*fact(n-1);

print(fact(4));
'''
def fib(n):
    if n <= 0 :
         return("invalid");
    elif n == 1 :
         return 0;
    elif n == 2:
         return 1;
    return fib(n-1)+fib(n-2)

print(fib(6))

# return types for a function

# 01.Without Return Type Annotation (Standard Python) : Python functions do not require explicit return type declaration
def add(a, b):
    return a + b  
print(add(2,3));

# 02.With Return Type Annotation (Using Type Hints) : You can specify the return type using (->) type after the parameter list:
def add(a: int, b: int) -> int :
    return a + b
print(add(2.3,3.2));

# 03. Multiple Return Types (Union) : For functions returning different types, use typing.Union:

from typing import Union

def process(value: int) -> Union[str, int]:
    if value > 10:
        return "Large"
    return value
print(process(11));

# 04. Functions Without a Return Statement : If a function doesn't explicitly return a value, it returns None by default:

def greet(name: str) -> None:
    print(f"Hello, {name}")
greet("char");
# Here, -> None indicates that the function does not return a meaningful value.