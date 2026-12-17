s# DICTIONARY IN PYTHON
# It is collection of key-value pairs
# syntax: dict_name = {key1: value1 , key2 : values2 , ...}
# cannot have two items with same key.

# Important Characteristics of Dictionaries
# - Dictionaries are written using {} curly brackets.
# - They store information in key-value pairs.
# - Keys must be unique.
# - Values can be duplicated.
# - Dictionaries are mutable, meaning you can change their data.
# - They preserve insertion order in modern Python.
# - Keys must be hashable (for example, strings, numbers, and tuples containing hashable values).

car = {'brand' : "Honda" , 'model' : 'q7' }
print(car)
car2 = {'brand' : "Mercedes" , "model" : "q90" , "model" : "q8" } #duplicate not allowed
print(car2)

# Dictionaries are mutable (changeable)
house = {"color" : "black-white" , "size" :"12feet-12feet"}
house['color'] = "red-yellow"
print(house)

# Length of a Dictionary
# can be determined using the len() function
#Gives the count of key-values pairs of a dictionary
print(len(house)) #2 key-value pairs

# The dict() Constructor 
# alternative way to create a dictionary

laptop = dict(brand = "lenovo" , genz = "6th")
# print(laptop)

# Accessing Values using Key Names
# syntax  dict_name[key]
print(laptop["brand"])

# Accessing Values using get() Method
# syntax dict_name.get(key)
print(laptop.get("brand"))


# Accessing Keys using keys() Method
# syntax dict_name.keys()
print(car.keys())

car["fuel_tank"] = "petrol"
print(car)

# Accessing item using items method():
# syntax dict_name.items()
print(car.items())

# Removing an item using pop method
# deleted item's value
# syntax dict_name.pop(key)
print(car.pop("fuel_tank"))
print(car)

#Removing an item using popitem method
# return the deleted last item as a tuple
# syn dict_name.popitem()
car.popitem()
print(car)

# del method
# syn del dict_name(key)
# syn del dict_name() to entire dictionary

del laptop

# clear method
# syn dict_name.clear()


# Copying dictionary 
# new_dict = dict_name.copy

country = {"Name":"Pakistan","flag_color" : "white_green" , "independent" : "1947"}
new_country = country.copy()
country["population"] = "23 cores"
print(country)
print(new_country)

# copyiny dictionar using dict method
laptop2 = dict(laptop_new)