"""
Demonstrates a basic class with instance attributes and methods, using a Grasshopper example.

Demonstra uma classe básica com atributos e métodos de instância, usando um exemplo de Gafanhoto.
"""

# Class Declaration

class Grasshopper:
    """
    Represents a grasshopper with a name and age, supporting birthdays and status messages.

    Representa um gafanhoto com nome e idade, suportando aniversários e mensagens de status.
    """
    def __init__(self): # Constructor Method
        """
        Initializes the grasshopper with default empty name and zero age.

        Inicializa o gafanhoto com nome vazio e idade zero por padrão.
        """
        # Instance Attributes
        self.name = ''
        self.age = 0

    # Instance Methods
    def birthday(self):
        """
        Increases the grasshopper's age by one year.

        Aumenta a idade do gafanhoto em um ano.
        """
        self.age += 1

    def message(self):
        """
        Returns a message introducing the grasshopper's name and age.

        Retorna uma mensagem apresentando o nome e a idade do gafanhoto.
        """
        return f"\n{self.name} is a grasshopper and is {self.age} years old. "

# Object Declaration
g1 = Grasshopper() # When we do this, we are creating an object
                 # The parentheses are a call to the constructor method

g1.name = 'Matheus' # Attribute
g1.age = 21 # Attribute
g1.birthday() # Method
print(g1.message()) # Method

g2 = Grasshopper()
g2.name = 'Geovanna'
g2.age = 20
g2.birthday()
print(g2.message())

g3 = Grasshopper()
g3.name = 'Marcelo'
g3.age = 44
g3.birthday()
print(g3.message())