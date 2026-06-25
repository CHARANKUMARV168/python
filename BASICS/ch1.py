# Description: This is a simple python script to print hello world
print("hello");

# TOPICS COVERED IN THE THE PAGE :
# 01. Variables
# 02. Primary data types
# 03. Operators
# 04. Typecasting
# 05. Input method
# 06. Conditional statements
# 07. Loops
# 08. Range function
# 09. Break statement
# 10. Continue statement
# 11. Pass statement
'''
python applications :
> data analysis
> web scrapping
> big data
> finance
> computer vision
> nlp 
> ml
> dl 

'''
'''
# variable declaration
a = 1; # var container stores value of type int
b = "hello"; # var container stores value of type string 
c = 1.5; # var container stores value of type float
print(a);
print(b);
print(c);

#primary data types : python treats them as objects
a = 2; # int
b = 2.5; # float
c = "hello"; # string
d = True; # boolean 1 : true and 0 : false
# none data typ :None keyword is used to define a null value, or no value at all. None is not the same as 0, False, or an empty string
e = None;

#function to get the type of the variable
#type(object) : returns class type of the argument(object) passed as parameter.
print(type(e));
 
#opeartors in python : follows bodmas rule

#01. Arithmetic operators
b = 2+2; # return sum (+)
b = 2-2; # return difference (-)
b = 2*2; # return product (*)
#The (/) division operator :  returns type float , even if the division is between two integers.
x = 2/2; 
print(x);
#The (//) floor division operator :  returns type int (only whn two operands are int)
y = 4.2 // 2.2;
print(y);
z = 2//2
print(z);

#02. Assignment operators

#The (=) assignment operator : assigns the value of the right operand to the left operand.
i = 4;

# syntax : *= : any arithmetic operator followed by = ; performs airthmetic operation and then assigns the value to the left operand 
i += 2; # i = i + 2 increment the value and then assign
print(i);
i -= 2; # j = j - 2 decrement the value and then assign
print(i);
i *= 2; # j = j * 2 multiply the value and then assign
print(i);
i /= 2; # j = j / 2 divide the value and then assign
print(i);


#03. Comparison operators : returns boolean value on comaprison of two operands , true if both operands satisfy the operator else false
i = 10;
j = 20
print(i == j); # (==) equal operator 
print(i > j); # (>) greater than operator
print(i < j);  # (<) less than operator
print(i >= j); # (>=) greater than or equal to operator
print(i <= j); # (<=) less than or equal to operator
print(i != j); # (!=) not equal to operator

#04. Logical operators : returns boolean value on logical operation on two operands
p = 10;
q = 20;
# and operator (and) : returns true if both operands/conditions are true else false
print( p==q and p> q );
# or operator (or) : returns true if any one of the operands/conditions is true else false
print( p==q or p> q );
# not operator (not) : returns true if the condition is false else true
print( not(p==q) );

# 05.identify opeator : returns boolean value on comparison of memory location of two operands
# is opearator
# is not operator

a = [1, 2, 3]
b = a  # b refers to the same object as a

# is Operator : Returns True if both variables point to the same object in memory.
# in simple word if a "is" in same memory location as b return true else false
print(a is b)  # True

# is not Operator : Returns True if both variables do not point to the same object in memory.
# in simple word if a "is not" in same memory location as b return true else false
print(a is b)  # False

# note : difference between == and is operator
# == : returns true if the values of two operands are equal
# is : returns true if the memory location of two operands is same


# 06. Membership operators : returns boolean value on checking the presence of an element in a sequence
# in operator : in → Returns True if a value is present in a sequence (list, tuple, string, dictionary, etc.).
# not in operator : not in → Returns True if a value is not present in a sequence (list, tuple, string, dictionary, etc.).

fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)  # True
print("grape" in fruits)   # False

numbers = (1, 2, 3, 4, 5)
print(10 not in numbers)  # True
print(3 not in numbers)   # False
#With Strings
text = "Hello, Python!"
print("Python" in text)  # True
print("Java" in text)    # False
#With Dictionaries (checks keys, not values)
student = {"name": "Alice", "age": 20}
print("name" in student)     # True (checks keys)
print("Alice" in student)    # False (not checking values)

# 07. Bitwise operators : returns boolean value on bitwise operation on two operands by performing bit by bit operation on operands in the binary form
a = 5   # 0101
b = 3   # 0011

# & : Bitwise AND
print(a & b)  # Output: 1 (0001)

# | : Bitwise OR
print(a | b)  # Output: 7 (0111)

# ~ : Bitwise NOT
print(~a)     # Output: -6 (1010)

# ^ : Bitwise XOR
print(a ^ b)  # Output: 6 (0110)

# << : Bitwise left shift
print(a << 1) # Output: 10 (1010)

# >> : Bitwise right shift
print(a >> 1) # Output: 2 (0010)

#typecasting : converting one data type to another

# primary data types conversion
#int() : converts any data type to integer
a = int(2.5); # 2

#float() : converts any data type to float
b = float(2); # 2.0

#str() : converts any data type to string
c = str(2); # "2" is a string literal

#bool() : converts any data type to boolean
d = bool(2); # True

# expressions : combination of operands and operators is called exp 

#input() : Method which allows user to emter i/p data from the keyboard
#syntax : input(prompt)
#prompt : A string, representing a default message before the input.
#returns : returns the entered data as string

name = print(input("Enter your name: "));
a = input("Enter a number: ");
print(a);


# input method returns the entered data as string even if the entered data is of type int or float
name = (input("Enter value : "));
print(type(name));

#typecasting the input data of string type as per input method to required data type
num = int(input("Enter value : ")); # in this case is int type
print("enter the val the sq is : ", num*num);

# conditional statements : statemnets which evaluate the condition and then allow execution of code
# if statement : if the condition is then perform set of statements(one way of checking the condition)
# elif statement(else if) : if there are multiple conditions to check .
# else statement : executes the default block if all the conditions fail

# print yes when age entered is 18
a = input("enter the age:");
age = int(a)
if ( age >= 0 and  age <= 12) :  
    print("kid");
elif(age > 12 and age <= 19 ) : 
    print("teen");
else :
    print(" adult")

# note : remember indentation space after each cond is mandatory
'''
'''
# loops : statements which allow the execution of a block until the condtion is false (satisfaction + 1 = makes the condition false)

# 01.for loop : used to iterate over a sequence (list, tuple, string, dictionary, set, etc.)
l1 = [1, 2, 3, 4, 8]
for item in l1:
   print (item);
# observation : no need of initialization and updation of for lopp
# just use a var and it automatically intializes to the first element and iterates over
# the for loop terminates on its own when the last element is reached

l2 = [2,4,6,8,12,13,15]
for item in l2:
    if(item%2 == 0):
        print(item);

'''
'''
# 02. while loop : the while block is executed till condition is evaluated and returns true

i = 0;
while (i <= 2 ) :
    print("fkng cold");
    i = i+ 1;

#observation : we should initialize and update the var manually and build up the termination condition

# range function : used to generate a sequence of numbers
# syntax : range(start, stop, step) 
# start : optional, an integer number specifying at which position to start. Default is 0
# stop : required, an integer number specifying at which position to stop (not included).
# step : optional, an integer number specifying the incrementation. Default is 1


#for( int i = 0; i < 5; i++)
for i in range(5):
    print(i);
#for( int i = 0; i < 10; i+=2)
for i in range(0, 10, 2):
    print(i);

'''
'''
#for loop with else block : else block is executed when the for loop is terminated
for i in range(5):
    print(i);
else :
    print("loop terminated");

l = [1,2,3,4,5]
for i in l :
    print(i);
else :
    print("for loop terminated with else block");

# while loop with else block : else block is executed when the while loop is terminated
i = 6;
while(i<5):
     print(i);
     i = i+1;
else :
    ("while loop whith else block");

#observation : in case of for loop the else block acts as a termination block which gets executed when the loop is terminated
# in case of while loop the else block does not get executed as the loop is terminated by the condition itself

#break statement : simply implies that if the condn then break the loop 
# work until condn is meet and once statisfied leave the rest of work

for i in range(5):
    if(i > 3):
        break; # mean : end the work when i > 3
    print(i);

#continue : simply skip the current work and move to the next iteration
# work until condn is meet once the condn is meet then skip that particular part nd then continue with the rest
'''
for i in range(5):
    if(i == 3):
        continue; # mean : skip 3 nd print the rest
    print(i);  #o/p : 0 1 2 4

#pass statement : used as a placeholder for future code
# pass is a null statement , which says do nothing

for i in range(5):
    if(i == 3):
        pass; # mean : do nothing : i.e. dont skip or break 
    print(i);  #o/p : 0 1 2 3 4

# done with basics of python 