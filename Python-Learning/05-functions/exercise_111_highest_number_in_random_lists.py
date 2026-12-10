"""
Generates 7 lists of random numbers and displays each sorted along with its highest value.

Gera 7 listas de números aleatórios e exibe cada uma ordenada junto com seu maior valor.
"""

from random import randint


def highest(lst):
    """
    Sorts a list in descending order and displays it along with its highest value.

    Ordena uma lista em ordem decrescente e a exibe junto com seu maior valor.

    Args:
        lst (list): The list of numbers to sort and analyze.

    Returns:
        None
    """
    
    lst.sort(reverse=True)
    
    print(f'The lists: {lst}, The highest number in each of them: {max(lst)}')
    
    
    

for _ in range (0,7):
    number_list = []
    for _ in range(0,7):
        
        number_list.append(randint(0,10))
    highest(number_list)

