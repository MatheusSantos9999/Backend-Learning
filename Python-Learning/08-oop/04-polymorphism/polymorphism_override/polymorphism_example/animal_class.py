from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name:str = ''):
        self.name = name
        

    @abstractmethod
    def make_sound(self):
        pass
        

class Duck(Animal):
    def make_sound(self):
        print(f'{self.name} is quacking')

class Dog(Animal):
    def make_sound(self):
        print(f'{self.name} is barking')

class Spitz(Dog):
    def make_sound(self):
        print(f'{self.name} is saying "au!au!au!au!au!au!au!"')

class Pitbull(Dog):
    def make_sound(self):
        print(f'{self.name} is saying "RUF, RUF, RUF"')


class Cat(Animal):
    def make_sound(self):
        print(f'{self.name} is mewing')

class Chicken(Animal):
    def make_sound(self):
        print(f'{self.name} is restauring the soviet union')