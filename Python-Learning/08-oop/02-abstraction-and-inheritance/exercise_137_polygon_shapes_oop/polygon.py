"""
Creates an abstract Polygon class and two concrete shapes (Square and Circle) that implement it.

Cria uma classe abstrata Polygon e duas formas concretas (Square e Circle) que a implementam. 
"""

from abc import ABC, abstractmethod


class Polygon(ABC):

    """
    Represents an abstract polygon, requiring subclasses to implement perimeter and area.

    Representa um polígono abstrato, exigindo que as subclasses implementem perímetro e área.
    """

    def __init__(self, sides = 0):
        """
        Initializes the polygon with the given number of sides.

        Inicializa o polígono com a quantidade de lados informada.
        """
        self.side_quantity = sides

    @abstractmethod
    def perimeter(self):
        """
        Calculates the polygon's perimeter. Must be implemented by subclasses.

        Calcula o perímetro do polígono. Deve ser implementado pelas subclasses.
        """
        pass
    
    @abstractmethod
    def area(self):
        """
        Calculates the polygon's area. Must be implemented by subclasses.

        Calcula a área do polígono. Deve ser implementado pelas subclasses.
        """
        pass


class Square(Polygon):
    """
    Represents a square, a polygon with 4 equal sides.

    Representa um quadrado, um polígono com 4 lados iguais.
    """
    def __init__(self, sides = 1):
        """
        Initializes the square with 4 sides of the given length.

        Inicializa o quadrado com 4 lados do comprimento informado.
        """
        super().__init__(4)
        self.sides = sides

    def perimeter(self):
        """
        Calculates and returns the square's perimeter.

        Calcula e retorna o perímetro do quadrado.
        """
        per = self.sides * self.side_quantity
        return per

    def area(self):
        """
        Calculates and returns the square's area.

        Calcula e retorna a área do quadrado.
        """
        ar = self.sides * self.sides
        return ar


class Circle(Polygon):
    """
    Represents a circle, calculating its perimeter and area based on its radius.

    Representa um círculo, calculando seu perímetro e área com base no raio.
    """
    def __init__(self, radius, sides = 0):
        """
        Initializes the circle with the given radius.

        Inicializa o círculo com o raio informado.
        """
        super().__init__()
        self.radius = radius
        
    def perimeter(self):
        """
        Calculates and returns the circle's circumference.

        Calcula e retorna a circunferência do círculo.
        """
        per = 2 * 3.14 * self.radius
        return per
    
    def area(self):
        """
        Calculates and returns the circle's area.

        Calcula e retorna a área do círculo.
        """
        ar = 3.14 * (self.radius ** 2)
        return ar

    