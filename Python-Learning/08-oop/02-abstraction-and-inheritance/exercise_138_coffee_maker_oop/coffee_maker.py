"""
Creates an abstract HotDrinks class using the template method pattern, with Coffee, Tea and Milk as concrete drinks.

Cria uma classe abstrata HotDrinks usando o padrão template method, com Coffee, Tea e Milk como bebidas concretas.
"""

from abc import ABC, abstractmethod

class HotDrinks(ABC):
    """
    Represents an abstract hot drink, defining the fixed preparation steps while leaving mix and serve to subclasses.

    Representa uma bebida quente abstrata, definindo os passos fixos de preparo e deixando misturar e servir para as subclasses. 
    """

    def __init__(self):
        pass

    def prepare(self):
        """
        Runs the full preparation sequence: boiling water, mixing, and serving.

        Executa a sequência completa de preparo: fervura de água, mistura e serviço.
        """
        content = '--- Starting Preparation ---'
        content += self.boil_water()
        content += self.mix()
        content += self.serve()
        content +='\n--- ready-to-drink beverage ---'

        return content

    def boil_water(self):
        """
        Returns the fixed first step, boiling water at 100 degrees Celsius.

        Retorna o primeiro passo fixo, ferver a água a 100 graus Celsius.
        """
        return f'\n1. Boiling Water in 100 degrees Celsius'

    @abstractmethod
    def mix(self):
        """
        Mixes the drink's ingredients. Must be implemented by subclasses.

        Mistura os ingredientes da bebida. Deve ser implementado pelas subclasses.
        """
        pass

    @abstractmethod
    def serve(self):
        """
        Serves the finished drink. Must be implemented by the subclasses.

        Serve a bebida pronta. Deve ser implementado pelas subclasses.
        """
        pass


class Coffee(HotDrinks):
    """
    Represents a coffee, prepared by passing pressurized water through ground coffee.

    Representa um café, preparado passando água pressurizada pelo café moído.
    """
    def __init__(self):
        pass

    def mix(self):

        return f'\n2. Passing pressurized water through the ground coffee'

    def serve(self):
        
        return f'\n3. Serving in a small cup'


class Tea(HotDrinks):
    """
    Represents a tea, prepared by dipping an herbal sachet into hot water.

    Representa um chá, preparado mergulhando um sachê de ervas na água quente.
    """
    def __init__(self):
        pass

    def mix(self):

        return f'\n2. Dipping the herbal sachet into the water'

    def serve(self):
        
        return f'\n3. Serving in a porcelain mug with lemon'


class Milk(HotDrinks):
    """
    Represents steamed milk, prepared by passing pressurized steam through it and pouring over coffee.

    Representa leite vaporizado, preparado passando vapor pressurizado por ele e despejando sobre o café.
    """
    def __init__(self):
        pass

    def mix(self):

        return f'\n2. Passing pressurized steam through the steam wand'

    def serve(self):
        
        return f'\n3. Pouring into the large mug, which already has coffee in it'

    