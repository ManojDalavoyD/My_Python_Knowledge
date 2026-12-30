# function:independent block of code that performs a specific task.

# method: function that is associated with an object.

# example of function:
def greet(name):
    print("Hello", name, "! Welcome to Python Programming.")


greet("Satwik")

# example of method:


class Greet:
    name = ""

    def __init__(self, name):
        self.name = name

    def greet2(self, name):
        print("Hello", name, "! Welcome to Python Programming.")

    def print_name(self):
        print(self.name)


greet_obj = Greet("Thanushri")
greet_obj.print_name()

print(type(greet_obj))

# The main difference between a function and a method is
# that a function is a standalone block of code that can 
# be called independently, 
# while a method is a function that is associated 
# with an object and can only be called on that object.
