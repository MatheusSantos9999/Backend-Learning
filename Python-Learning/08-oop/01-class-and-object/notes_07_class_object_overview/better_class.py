"""
Demonstrates a class with a docstring and dunder methods (__str__, __getstate__).

Demonstra uma classe com docstring e métodos dunder (__str__, __getstate__).
"""

class Grasshopper:
    # def __init__(self, name = '', age = 0): # turns parameters optional
    """
    Represents a grasshopper (a person with a name and age). Usage: variable = Grasshopper(name, age).

    Representa um gafanhoto (uma pessoa com nome e idade). Uso: variavel = Grasshopper(name, age).
    """
    def __init__ (self, name, age): # In this case the parameters are necessary
        """
        Initializes the grasshopper with a required name and age.

        Inicializa o gafanhoto com nome e idade obrigatórios.
        """
        self.name = name
        self.age = age

    def birthday(self):
        """
        Increases the grasshopper's age by one year.

        Aumenta a idade do gafanhoto em um ano.
        """
        self.age += 1

    def __str__(self): # Dunder Method
        """
        Returns a readable message with the grasshopper's name and age.

        Retorna uma mensagem legível com o nome e a idade do gafanhoto.
        """
        return f"\n{self.name} is a grasshopper and is {self.age} years old. "

    def __getstate__(self):
        """
        Returns a formatted summary of the grasshopper's internal state.

        Retorna um resumo formatado do estado interno do gafanhoto.
        """
        return f"\nStatus: name = {self.name} ; age = {self.age}"
        

person1 = Grasshopper('Maria', 17)
print(person1)

print(person1.__doc__)
print(person1.__dict__) # Shows the attributes as a dictionary
print(person1.__getstate__()) # Shows the state as a dictionary, and is a method
print(person1.__class__)