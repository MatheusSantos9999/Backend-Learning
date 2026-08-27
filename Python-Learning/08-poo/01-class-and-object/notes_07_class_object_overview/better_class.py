"""
Demonstrates a class with a docstring and dunder methods (__str__, __getstate__).
Demonstra uma classe com dosctring e métodos dunder (__str__, __getstate__).
"""

class Grasshopper:
    #def __init__ (self, name = '', age = 0): #turns paramaters optional
    """
    class Grasshopper:
    
        This class creates a grasshoper, which is a person that has name and age.
        To create a new person, do this:
        variable = Grasshopper(name, age)
    """
    def __init__ (self, name, age): # In this case the parameters are necessary
        self.name = name
        self.age = age

    def birthday(self):
        self.age += 1

    def __str__(self): # Dunder Method
        return f"\n{self.name} is a grasshopper and is {self.age} years old. "

    def __getstate__(self):
        return f"\nStatus: name = {self.name} ; age = {self.age}"
        

person1 = Grasshopper('Maria', 17)
print(person1)

print(person1.__doc__)
print(person1.__dict__) # Shows the attributes as a dictionary
print(person1.__getstate__()) # Shows the state as a dictionary, and is a method
print(person1.__class__)