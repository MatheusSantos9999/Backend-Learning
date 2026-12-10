"""
Displays a colored panel and shows the interactive help for whatever command the user chooses.

Exibe um painel colorido e mostra a ajuda interativa para o comando escolhido pelo usuário.
"""

from random import randint
reset = '\033[0m'


def show_help(choice):
    """
    Displays the built-in Python help for a given input.

    Exibe a documentação interativa nativa do Python para a entrada informada.

    Args:
        choice (str): The name of the function or command to look up help for.

    Returns:
        None
    """
    return help(choice)


while True:
    color = randint(40, 47)

    user_input = input("\nEnter the command you want to select from the interactive help: ")

    print(f"\033[{color}m" + ('-' * 15) + f"{reset}")
    print(f"\033[{color}m" + f"FUNCTION {user_input}" + (" " * 5) + f"{reset}")
    print(f"\033[{color}m" + ('-' * 15) + f"{reset}")

    x = show_help(user_input)

    print(f'\n{x}')

    keep_going = ''

    while True:
        keep_going = input('\nEnter [y] to continue or [end] to stop: ').strip().lower()

        if keep_going != 'y' and keep_going != 'end':
            print("\nInvalid value, please enter a valid value next time")

        if keep_going == 'y' or keep_going == 'end':
            break

    if keep_going == 'end':
        break
        
        





