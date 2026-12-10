"""
Displays a message surrounded by a border that adapts to the message length.

Exibe uma mensagem cercada por uma borda que se adapta ao comprimento da mensagem.
"""


def special_print(msg, size):
    """
    Prints a message surrounded by a border of dashes matching its length.

    Imprime uma mensagem cercada por uma borda de traços correspondente ao seu comprimento.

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


