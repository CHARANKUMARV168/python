# chapter 05 : dictonary and sets 

# dictonary is type of collection having key value pairs 
# key : is an index by label 
# keys are unique and immutable
# values are immutable,mutable or duplicate 


a = {1 : "one",    # {key : value}
     2 : "two",    # key is unique and immutable
     3 : "three",  # value can be mutable or immutable
}
print(a)          # prints the whole dictonary : in key value pair format 
print(a.keys())   # returns the keys of the dictonary
print(a.values()) # returns the values of the dictonary
print(a.items())  # returns the key value pairs of the dictonary : in tuple format 
print(a[1])       # returns the value of the key

'''
propperties of dictonary :
1. dictonary is unordered collection of key value pairs
2. dictonary values are mutable
3. dictonary is indexed by keys
4. cannot contain duplicate keys
5. keys are immutable
6. indexing starts from 1
'''

# sets : data type having unique values is known as sets 
# collection of non repetitive values
s = set();
print(s) # empty set
s = {1,2,3,4,5,6,7,8,9};
s.add(1); 3 # since 1 already exist it will not added 
print(s) 

del(a[1])
print(a)
print("1" in a)