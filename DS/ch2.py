# DATA STRUCTURE : CHAPTER 01 : LISTS 

# lists : the data type which can store values of any data type in contiguous memory blocks into a single list 
# A list can have any data type, including list, tuples, etc., as its element.

# declaration synatax :
freinds = ["apple","rohan",7,False];
# accessing elements of list : positive indexing
print(freinds[0])
print(freinds[1])
print(freinds[2])
print(freinds[3])
print(freinds)
print(type(freinds))

# indexing is same as strings : negative indexing
print(freinds[-1]);
print(freinds[-2]);
print(freinds[-3]);
print(freinds[-4]);
print(freinds.reverse())

# slicing of list : same as strings
print(freinds[0:3])  # from 0 to 2 (< 3)

# slicing by skipping a value : (some error)
print(freinds[0:3:1]) 

# deleting a value 
del freinds[0]
print(freinds) 

# mulitidimensional list :
mul_list = [[1,2,3],["ck","ak"],[1.2,2.2,2.3]]

# accessing elements of multidimensional list :

# a) accesing the first list (0th element) of multidimensional list
print(mul_list[0]) 
# b) accessing the first element of the first list (0th element) of multidimensional list
print(mul_list[0][0])

# OPEARTION ON LISTS
l1 = [1,2,3]
l2 = [4,5,6]

# 01)concatenation of two lists
print(l1 + l2) 

# 02)repetition of a list (multiplication)
print(l1 * 2)

# 03)membership operator : checks a value is present in the list or not : return type : boolean
# in operator : checks if the value is present in the list
# not in operator : checks if the value is not present in the list 
print(1 in l1) 
print(1 not in l1)

# 04)Iteration : process of going through each element of the list.
# 01) for loop
for i in l1:
    print(i*2)

# BUILT IN METHODS IN LISTS :

# 01) append() : adds a value at the end of the list
print(l1.append(10))  # returns none
print(l1)

# 02) extend() : adds a list at the end of the list
l1.extend(l2) 
print(l1)

# 03) insert() : adds a value at the specific index of the list
l1.insert(2, 20)
print(l1) 

# 04) remove() : removes a value from the list
l1.remove(20)
print(l1)

# 05) pop() : removes the last value from the list
l1.pop()
print(l1)

# 06) index() : returns the index of the first occurrence of the value in the list
print(l1.index(2)) 

# 07) count() : returns the number of occurrences of the value in the list
print(l1.count(2))
