# CONCEPT IN THIS CHAPTER :
# 01.INTRO TO STRING
# 02.STRING DECLARATION
# 03.IMMUTABLE NATURE
# 04.STRINGS CONCATENATION AND REPETITION
# 05.INDEXING AND ACCESSING CHARACTERS
# 06.SLICING
# 07.ESCAPE CHARACTERS(REFER NOTES)
# 08.BUILT IN METHODS(REFER NOTES)

# STRINGS : they are treated as objects in python.
# unlike other lang strings are not terminated by null character 
# python keeps the track of length internally 
# the length is dynamic and lang is capable of storing the char and their lengths separate from actual data (other data)

#STRING : sequence of characters enclosed in quotes
# declaration methods :
# 01. single quoted strings : a = 'hurry'
# 02. double quoted strings : a = "hurry"
# 03. triple quoted strings : a = '''hurry'''
str = "strings in python";
print(str);

# MULTILINE STRINGS : use of triple quotes
s = '''hello world
this is a multipleline string'''
print(s)

# deleting a string : del keyword
del s

# IMMMUTABILITY : since strings are treated as obj they cannot be modified 
# changes in place of string can only be done by creating a new string 

# STRINGS CONCATENATION AND REPETITION :

# 01.concatenation can be done through (+) operator b/w two words :
print("str1\t" + "str2")
# 02.repetition can be done through (*) operator b/w string and int val indicating no of repetation times 
print("hello\n" * 3)

# STRINGS LENGTH :

# function : len(string)
print(len("hello"))

# INDEXING OF STRING :
# CONSIDERATION : FROM LEFT TO RIGHT : START INDEX : 0  (AND) END INDEX : TOTAL.NO.OF.LETTERS - 1
# CONSIDERATION : FROM RIGHT TO LEFT : START INDEX : -1  (AND) END INDEX : TOTAL.NO.OF.LETTERS (letters are indexed negatively)

# ACCESSING CHARACTERS IN STRING :
s = "hello"
# Using positive indexing : 0 1 2 3 4
print(s[0]);
# using negative indexing : -5 -4 -3 -2 -1
print(s[-5]);

# SLICING : EXTRACTING A SUBSTRING FROM THE GIVEN STRING (THE SUBSTRING WILL HAVE CHAR B/W THE DESIRED INDEX VALUES)
# SYNTAX : STRING_VAR[START_IND : END_IND];
print(s[0 : 3]) # from 0 to 2 (< 3)
# observation : it iterates from the starting index to index pos less than the ending index
# in general from start to to last-1 char
# default conditions in slicing
# 01. if we dont mention the starting index it will be set to (0 || no.of.letters)
# 02. if we dont mention the ending index it will be set to (no.of.letters -1 || -1)

# SLICING BY SKIPING A VALUE :
# SYNTAX : STR_VAR[ START_INDEX : END_INDEX : NO.OF.POSITIONS.TO.SKIP + 1 ]
word = "amazing"
print(s[::2])
print(word[0:6:1]) # prints the whole except the last val (termination : 5 < 6)
print(word[0:6:2]) # prints aai skips one values
print(word[0:6:3]) # prints az skips two values 

# ESCAPE CHARACTERS IN PYTHON:
# newline : (\n) : get the next working resultant to the next line
# tab space : (\t) : provide a tab space b/w the resultant 
# backslash : (\\) : inserts backslash

# formatting string 

# 01. 
s = "My name is {} and I am {} years old.".format("Alice", 22)
print(s)

# 02
name = "Alice"
age = 22
print(f"Name: {name}, Age: {age}")

# BUILT IN FUNCTIONS    
print(len("hello") )      
print("hello".upper());           # converts all all the letters to uppercase
print("HELLO".lower());           # converts all all the letters to lowercase
print("hello world".title());     # captilizes first word of each letter 
print("hello world".capitalize()) # captilizes first word of string
print("Hello".swapcase())         # swaps lower to upper and vice versa 
print("hello".find("e"))          # returns index of sub string or -1 if not found
print("    gfg    ".strip())      # removes leading and trailing spaces   
print("hello".replace("l", "p"))  # replaces the first letter with the second letter i.e l with p

test = "miachel"
print(test[::2])