""" Displays a message surrounded by a border that adapts to the message length"""

def special_print(msg, size):
    """
    Prints a message surrounded by a border of dashes matching its length.

    Args:
        msg (str): The message to display.
        size (int): The number of dashes to print in the border.
    
    Returns:
        None
    """

    print('-' * size)
    print(msg)
    print('-' * size)

message = input('Enter a message: ')
n = len(message) 

special_print(message, n)

