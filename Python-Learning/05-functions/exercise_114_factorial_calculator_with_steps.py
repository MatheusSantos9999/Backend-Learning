"""
Calculates the factorial of a number and optionally displays the step-by-step calculation.

Calcula o fatorial de um número e opcionalmente exibe o cálculo passo a passo.
"""

import os


def clear_screen():
    """
    Clears the terminal screen at the end of the program.

    Limpa a tela do terminal ao final do programa.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def factorial(n, show=False):
    """
    Calculates the factorial of a number, optionally returning the step-by-step values.

    Calcula o fatorial de um número, retornando opcionalmente os valores passo a passo.

    Args:
        n (int): The number to calculate the factorial of.
        show (bool): Whether to return the step-by-step calculation.

    Returns:
        list: The sorted list of step-by-step factorial values, if show is True.
    """
    f = 1
    i = 1
    for c in range(n, 0, -1):

        f *= c
    print(f)

    if show == True:
        steps = []
        for k in range(n, 0, -1):
            i *= k
            steps.append(i)

        clean_steps = list(set(steps))

        clean_steps.sort()

        return(clean_steps)
    else:
        print('\nThe calculation will not be shown')


while True:

    number = int(input('\nEnter the number you want to calculate the factorial of: '))

    decision = ''
    show_steps = False

    while True:
        decision = input('\nDo you want to see the factorial calculation process? [y] for yes, [n] for no: ').lower().strip()

        if decision == 'y':
            show_steps = True

        if decision in 'yn':
            break

    result = factorial(number, show_steps)
    print(result)

    keep_going = ''
    while True:
        keep_going = input('\nTo continue enter [y], to stop enter [n]: ').lower()

        if keep_going in 'yn':
            break
    if keep_going == 'n':
        break

clear_screen()

    


    