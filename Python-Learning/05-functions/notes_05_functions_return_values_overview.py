"""
Study notes covering Python interactive help, docstrings, optional parameters, variable scope, and return values.

Anotações de estudo sobre ajuda interativa, docstrings, parâmetros opcionais, escopo de variáveis e valores de retorno em Python.
"""

'''
# Shows documentation in Python
# help(range)
# help()
# print(input.__doc__)

def counter(start, end, step):
    """
    Performs a count and displays it on the screen.

    Args:
        start (int): The start of the count.
        end (int): The end of the count.
        step (int): The step of the count.

    Returns:
        None
    """
    current = start
    while current <= end:
        print(f'{current}', end='..')
        current += step
    print('END!')

counter(2, 10, 2)

help(counter)

# Optional parameters
# If a, b and c don't receive a value, they receive 0

def add(a=0, b=0, c=0):
    """
    Adds three numbers together and displays the result.

    Args:
        a (int): The first number.
        b (int): The second number.
        c (int): The third number.

    Returns:
        None
    """
    s = a + b + c
    print(f'The sum is {s}')

add(3, 2, 5)
add(8, 4)
'''
'''
def function():
    """
    Sets a global variable and displays its value inside the function.

    Returns:
        None
    """
    global number

    number = 10
    print(f'number inside is {number}')

number = 5

function()
print(f'number outside is {number}')


def add(a=0, b=0, c=0):
    """
    Adds three numbers together.

    Args:
        a (int): The first number.
        b (int): The second number.
        c (int): The third number.

    Returns:
        int: The sum of a, b and c.
    """
    total = a + b + c

    return total


# return sends the result back to whatever called the function
result1 = add(10, 20, 30)
result2 = add(40, 50, 60)
result3 = add(70, 80, 90)

print(f'The result of the 3 sums were: {result1} ; {result2} ; {result3}')

def factorial(num=1):
    """
    Calculates the factorial of a number.

    Args:
        num (int): The number to calculate the factorial of.

    Returns:
        int: The factorial of num.
    """
    result = 1
    for n in range(num, 0, -1):
        result *= n
    return result

factorial1 = factorial(5)
factorial2 = factorial(10)
factorial3 = factorial(15)

print(factorial1, factorial2, factorial3)


def is_even(number=0):
    """
    Checks whether a number is even.

    Args:
        number (int): The number to check.

    Returns:
        bool: True if the number is even, False otherwise.
    """
    if number % 2 == 0:
        return True
    else:
        return False

def clear_screen():
    """
    Clears the terminal screen, depending on the operating system.
    """
    os.system('cls' if os.name == 'nt' else 'clear')

import os
while True:
    print('Check to see if the value is even: ')
    value = int(input('Enter a value: '))

    if is_even(value):
        print('it is even')
    else:
        print('it is not even')

    keep_going = ''
    while True:
        keep_going = input('\nTo continue enter [y], to stop enter [n]: ')
        if keep_going in 'yn':
            break
    if keep_going == 'n':
        break
    clear_screen()
clear_screen()
'''
