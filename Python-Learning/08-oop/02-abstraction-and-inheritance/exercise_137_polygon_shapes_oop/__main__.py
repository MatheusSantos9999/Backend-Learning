"""
Demonstrates the Square and Circle classes by calculating and displaying their perimeter and area.

Demonstra as classes Square e Circle, calculando e exibindo seu perímetro e área.
"""

from polygon import *

def main():
    """
    Creates Square and Circle instances and prints their perimeter and area.

    Cria instâncias de Square e Circle e imprime seu perímetro e área.
    """
    square = Square(12)
    print(f'\nSquare perimeter: {square.perimeter()} cm')
    print(f'\nSquare area: {square.area()} cm2')

    circle = Circle(15)
    print(f'\nCircle perimeter: {circle.perimeter()} cm')
    print(f'\nCircle area: {circle.area()} cm2')

if __name__ == "__main__":
    main()

    