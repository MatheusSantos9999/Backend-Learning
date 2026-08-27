"""
Demonstrates the Warrior and Wizard classes battling each other and displaying their final status.

Demonstra as classes Warrior e Wizard lutando entre si e exibindo seu status final.
"""

from rich import inspect
from rpg_battle import *

def main():

    warrior = Warrior('Rodolfo', 3000)
    wizard = Wizard('Rodrigo', 2000)

    warrior.attack(wizard, 1000)
    wizard.attack(warrior, 1000)

    warrior.status()
    wizard.status()

if __name__ == "__main__":
    main()

