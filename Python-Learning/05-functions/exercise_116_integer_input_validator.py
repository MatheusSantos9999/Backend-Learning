"""
Validates that the user enters a valid integer, retrying until they succeed.

Valida se o usuário digitou um número inteiro válido, tentando novamente até obter sucesso.
"""

import os
number = 0
clear = ''


def clear_screen():
    """
    Clears the terminal screen.

    Limpa a tela do terminal.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def read_int(n):
    """
    Validates and reads an integer entered by the user, retrying until a valid one is entered.

    Valida e lê um número inteiro digitado pelo usuário, repetindo até que um valor válido seja informado.

    Args:
        n (str): The initial input value (unused, overwritten inside the function).

    Returns:
        int: The valid integer entered by the user.
    """
    while True:
        n = input('\nEnter an integer: ')
        try:

            numbers = int(n)
            print(f'Congratulations, you entered the number {numbers}!!!')
            return(numbers)


        except ValueError:
            print("Error, this is not an integer, try again")


number_result = read_int(number)

while clear != 'c':
    clear = input('\nEnter [c] to clear the screen: ').lower().strip()

    if clear == 'c':
        clear_screen()
        break


        


