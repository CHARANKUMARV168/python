# built in functions fr attributes in python
# ⚠️ always the attributes inside the built-in methods shd be in string format 

class vechicle :
    color = "blue"

car = vechicle()

# 01.getattr() : access the attribute of an object and returns the value
print(getattr(car,'color'))

# 02.hasattr() : checks fr the attribute > returns boolean value
print(hasattr(car,'color'))

# 03.setattr() : sets the val for an attr /orelse/ creates an attr if it does not exist
setattr(car,'color','red')
setattr(car,'wheels','four')
print(car.wheels)

# 04.delattr() : deletes an attr and raises an AttributeError if we try accesing it
delattr(car,'wheels')
try:
    print(car.wheels)
except AttributeError:
    print("Attribute 'wheels' has been deleted and does not exist.")


# del keyword = used to delete 

# 01. deletion of an class 
del vechicle

# 02. deletion of an attribute
del vechicle.color
