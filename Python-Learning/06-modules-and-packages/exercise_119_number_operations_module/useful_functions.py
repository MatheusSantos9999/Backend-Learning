""" Provides utility functions to calculate the factorial, double and triple of a number"""

def factorial(number):
    """
    Calculates the factorial of a number.

    Args:
        number (int): The number to calculate the factorial of.

    Returns:
        int: The factorial of the number.
    """
    result = 1
    for c in range(1, number + 1):
        result *= c
    return result

def double(number):
    """
    Calculates the double of a number.

    Args:
        number (int): The number to double.
    
    Returns:
        int: The doubled number.
    """
    return number * 2

def triple(number):
    """
    Calculates the triple of a number.

    Args:
        number (int): The number to triple.
    
    Returns:
        int: The tripled number.
    """
    return number * 3