"""
Generates 5 random numbers in a list and sums only the even ones.

Gera 5 números aleatórios em uma lista e soma apenas os pares.
"""

from random import randint


def draw_numbers(lst):
    """
    Generates 5 random numbers between 1 and 6 and appends them to the given list.

    Gera 5 números aleatórios entre 1 e 6 e os adiciona à lista informada.

    Args:
        lst (list): The list to append the random numbers to.

    Returns:
        None
    """
    for _ in range(0, 5):
        lst.append(randint(1, 6))
    print(lst)


def sum_even(lst):
    """
    Sums the even numbers contained in a list.

    Soma os números pares contidos em uma lista.

    Args:
        lst (list): The list of numbers to sum the even values from.

    Returns:
        None
    """
    
    total_sum = 0
    
    for pos in range(len(lst)):
        if lst[pos] % 2 == 0:
            total_sum += lst[pos]
        

        

    print(f'The sum of all even numbers is {total_sum}')




number_list = []
draw_numbers(number_list)
sum_even(number_list)

