# Object Oriented programming is the process of organising your code into neat little boxes that have their own properties and behaviour.
            # OR
# It is a way of designing programmes around objects.

#inheritance is when an object replaces another in a class.

# 4(iii)
def multiply_numbers(x,y):
 return 6*7
m=multiply_numbers(6,7)
print(m)
# when we are told to use a function we have to first define the funtion so that we make code act.
# we use return to work upon the two numbers.  
# The word product means to multiply so we multiply the numbers and get their product as 42


# 4(iv)
# We first define the properties the laptop has and we make the class.
class laptop:
 def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price

# Create an object (instance) of laptop
#instatiate is an oject of a class
my_laptop= laptop("apple", "2", "2000,000")

# Print attributes
print("brand:", my_laptop.brand)
print("model:", my_laptop.model)
print("price:", my_laptop.price)
# it will print the object

# 4(v) we are adding a method of display_specs
def display_specs(self):
        print(f"The display of the {self.brand} {self.model} has displayed.")

class laptop:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_specs(self):
        print(f"The display of the {self.brand} {self.model} has displayed.")

# Create an instance of laptop
my_laptop = laptop("apple", "2")

# Call the method
my_laptop.display_specs()












