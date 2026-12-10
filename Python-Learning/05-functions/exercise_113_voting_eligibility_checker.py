"""
Checks whether a person is required, allowed, or not allowed to vote based on their age.

Verifica se uma pessoa tem voto obrigatório, facultativo ou proibido com base em sua idade.
"""

import os


def calculate_age(birth_year):
    """
    Calculates a person's age based on their birth year.

    Calcula a idade de uma pessoa com base no ano de nascimento.

    Args:
        birth_year (int): The person's birth year.

    Returns:
        int: The calculated age.
    """
    age = 2026 - birth_year

    return age


def clear_screen():
    """
    Clears the terminal screen at the end of the program.

    Limpa a tela do terminal ao final do programa.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


while True:

    birth_year = int(input('\nEnter what year you were born: '))

    age = calculate_age(birth_year)

    if age >= 16 and age < 18 or age >= 70:
        print(f'\nYou are {age} years old and your vote is optional')

    elif age >= 18:
        print(f'\nYou are {age} years old and your vote is mandatory')

    else:
        print(f'You are {age} years old and your vote is not allowed!')

    keep_going = ''
    while True:
        keep_going = input('\nEnter [y] to continue, or [n] to stop: ').lower()
        if keep_going in 'yn':
            break
    if keep_going == 'n':
        break
clear_screen()

