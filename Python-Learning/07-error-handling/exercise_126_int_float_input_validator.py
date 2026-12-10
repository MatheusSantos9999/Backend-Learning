"""
Validates that the user enters a valid integer and a valid float, retrying until they succeed.

Valida se o usuário digitou um número inteiro e um número decimal válidos, tentando novamente até obter sucesso.
"""


def read_int(prompt):
    """
    Validates and reads an integer entered by the user, retrying until a valid one is entered.

    Valida e lê um número inteiro digitado pelo usuário, repetindo até que um valor válido seja informado.

    Args:
        prompt (str): The text displayed when asking the user for input.

    Returns:
        int: The valid integer entered by the user.
    """
    while True:
        try:
            integer_number = int(input(prompt))
            break

        except KeyboardInterrupt:
            print('The user stopped the program unexpectedly')

        except ValueError:
            print('You entered an invalid value, please try again')

    return integer_number


def read_float(prompt):
    """
    Validates and reads a float entered by the user, retrying until a valid one is entered.

    Valida e lê um número decimal digitado pelo usuário, repetindo até que um valor válido seja informado.

    Args:
        prompt (str): The text displayed when asking the user for input.

    Returns:
        float: The valid float entered by the user.
    """
    while True:
        try:
            float_number = float(input(prompt))
            break

        except KeyboardInterrupt:
            print('The user stopped the program unexpectedly')

        except ValueError:
            print('You entered an invalid value, please try again')

    return float_number


int_prompt = '\nEnter an integer number: '
float_prompt = '\nEnter a float number: '

integer = read_int(int_prompt)
float_result = read_float(float_prompt)

print(f'\nThe integer number entered was {integer}')
print(f'\nThe float number entered was {float_result}')
