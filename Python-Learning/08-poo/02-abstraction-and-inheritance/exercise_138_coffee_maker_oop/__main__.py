"""
Demonstrates the Coffee, Tea and Milk classes by preparing and displaying each drink.

Demonstra as classes Coffee, Tea e Milk, preparando e exibindo cada bebida.
"""

from coffee_maker import *

def main():

    coffee = Coffee()
    print(coffee.prepare())

    tea = Tea()
    print(tea.prepare())

    milk = Milk()
    print(milk.prepare())

if __name__ == "__main__":
    main()

