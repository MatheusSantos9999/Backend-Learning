"""
Defines an Animal hierarchy demonstrating polymorphism through abstract methods and multi-level method overriding.

Define uma hierarquia de Animal demonstrando polimorfismo por meio de métodos abstratos e sobrescrita em múltiplos níveis.
"""

from abc import ABC, abstractmethod


class Animal(ABC):
    """
    Abstract base class representing an animal that can produce a sound.

    Classe base abstrata que representa um animal capaz de emitir um som.
    """

    def __init__(self, name: str = ''):
        """
        Initializes the animal with a name.

        Inicializa o animal com um nome.
        """
        self.name = name

    @abstractmethod
    def make_sound(self):
        """
        Abstract method that subclasses must override to produce the animal's sound.

        Método abstrato que as subclasses devem sobrescrever para emitir o som do animal.
        """
        pass


class Duck(Animal):
    """
    Represents a duck that quacks.

    Representa um pato que grasna.
    """

    def make_sound(self):
        """
        Prints the duck's quacking sound.

        Exibe o som de grasnado do pato.
        """
        print(f'{self.name} is quacking')


class Dog(Animal):
    """
    Represents a dog that barks.

    Representa um cachorro que late.
    """

    def make_sound(self):
        """
        Prints the dog's barking sound.

        Exibe o som de latido do cachorro.
        """
        print(f'{self.name} is barking')


class Spitz(Dog):
    """
    Represents a Spitz dog breed with a rapid high-pitched bark.

    Representa um cachorro da raça Spitz com latido rápido e agudo.
    """

    def make_sound(self):
        """
        Prints the Spitz's distinctive rapid barking sound.

        Exibe o som de latido rápido característico do Spitz.
        """
        print(f'{self.name} is saying "woof! woof! woof! woof! woof! woof! woof!"')


class Pitbull(Dog):
    """
    Represents a Pitbull dog breed with a deep bark.

    Representa um cachorro da raça Pitbull com latido grave.
    """

    def make_sound(self):
        """
        Prints the Pitbull's deep barking sound.

        Exibe o som de latido grave do Pitbull.
        """
        print(f'{self.name} is saying "RUF, RUF, RUF"')


class Cat(Animal):
    """
    Represents a cat that meows.

    Representa um gato que mia.
    """

    def make_sound(self):
        """
        Prints the cat's meowing sound.

        Exibe o som de miado do gato.
        """
        print(f'{self.name} is meowing')


class Chicken(Animal):
    """
    Represents a chicken with a humorous overridden sound message.

    Representa uma galinha com uma mensagem de som sobrescrita bem-humorada.
    """

    def make_sound(self):
        """
        Prints the chicken's humorous custom action message.

        Exibe a mensagem bem-humorada personalizada da galinha.
        """
        print(f'{self.name} is restoring the Soviet Union')
