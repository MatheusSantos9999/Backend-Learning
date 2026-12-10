"""
Study notes covering Python functions without return values, parameters, *args, and list manipulation.

Anotações de estudo sobre funções em Python sem valor de retorno, parâmetros, *args e manipulação de listas.
"""

'''
# def show_line():
    """
    Prints a line of dashes.

    Returns:
        None
    """
    # print('--------------')

# show_line()

def message(msg):
    """
    Prints a message surrounded by a border of dashes.

    Args:
        msg (str): The message to display.

    Returns:
        None
    """
    print('------------------')
    print(msg)
    print('------------------')


# msg = input('\nEnter a message: ')
# message(msg)
message('Student system')

def add(a, b):
    """
    Adds two numbers and displays the result.

    Args:
        a (int): The first number.
        b (int): The second number.

    Returns:
        None
    """
    s = a + b
    print(f'The sum of A {a} + B {b} is {s}')

value1 = int(input('\nEnter the first value of the sum: '))
value2 = int(input('\nEnter the second value of the sum: '))

add(b=value1, a=value2)

def counter(*num):
    """
    Displays all the numbers received as arguments.

    Args:
        *num (int): A variable number of integer arguments.

    Returns:
        None
    """
    print(num)

counter(2, 3, 4)
counter(2, 5, 5, 5)
counter(7, 7, 7, 7, 7)

def double(lst):
    """
    Doubles every value in a list and displays it.

    Args:
        lst (list): The list of numbers to double.

    Returns:
        None
    """
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1
    print(lst)

values = [7, 3, 2, 1, 4]
double(values)

values.sort(reverse=True)
print(values)


def sum_all(*values):
    """
    Sums all the values received as arguments and displays the result.

    Args:
        *values (int): A variable number of integer arguments.

    Returns:
        None
    """
    s = 0
    for num in values:
        s += num
    print(f'The sum of all values is {s}')

i = 0
for i in range(1, 100):
    i += 1
sum_all(i)


def greet(*names):
    """
    Greets each name received as an argument.

    Args:
        *names (str): A variable number of names.

    Returns:
        None
    """
    for name in names:
        print(f'Hello, {name}')

guests = ['Alice', 'Bob', 'Charlie']
greet(*guests)
'''

