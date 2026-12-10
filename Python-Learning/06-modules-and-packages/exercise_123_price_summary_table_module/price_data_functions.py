"""
Provides utility functions to calculate a price summary table, including its double, half, increase, and decrease.

Fornece funções utilitárias para calcular e exibir uma tabela de resumo de um preço, incluindo dobro, metade, aumento e redução.
"""


def data_table(price, increase_percentage, decrease_percentage):
    """
    Creates a table containing the complete summary of a value.

    Cria e exibe uma tabela contendo o resumo completo de um valor.

    Args:
        price (float): The original value.
        increase_percentage (int): The percentage of increase.
        decrease_percentage (int): The percentage of decrease.

    Returns:
        None: Prints the table directly to the screen.
    """
    text = 'Value Summary'
    price_text = f'Analyzed Price: $ {price:.2f}'
    double_text = f'Double the Price: $ {double(price):.2f}'
    half_text = f'Half the Price: $ {half(price):.2f}'
    increase_text = f'{increase_percentage}% increase: $ {increase(price, increase_percentage):.2f}'
    decrease_text = f'{decrease_percentage}% decrease: $ {decrease(price, decrease_percentage):.2f}'

    x = print(f'{40 * "-"}',
              f'{text.center(40)}',
              f'{40 * "-"}',
              f'{price_text.center(40)}',
              f'{double_text.center(40)}',
              f'{half_text.center(40)}',
              f'{increase_text.center(40)}',
              f'{decrease_text.center(40)}', sep='\n')
    return x


def double(price):
    """
    Calculates and returns the doubled value.

    Calcula e retorna o valor dobrado.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: The doubled price.
    """
    return price * 2


def half(price):
    """
    Calculates and returns half of the value.

    Calcula e retorna a metade do valor.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: Half of the value.
    """
    return price / 2


def increase(price, increase_percentage):
    """
    Calculates and returns the percentage increase of a value.

    Calcula e retorna o aumento percentual de um valor.

    Args:
        price (float): The original value entered by the user.
        increase_percentage (int): The percentage of increase entered by the user.

    Returns:
        float: The increased price.
    """
    increased_price = price + (price * (increase_percentage / 100))
    return increased_price


def decrease(price, decrease_percentage):
    """
    Calculates and returns the percentage decrease of a value.

    Calcula e retorna a redução percentual de um valor.

    Args:
        price (float): The original value entered by the user.
        decrease_percentage (int): The percentage of decrease entered by the user.

    Returns:
        float: The decreased price.
    """
    decrease_price = price - (price * (decrease_percentage / 100))
    return decrease_price


if __name__ == '__main__':
    data_table(100, 10, 20)
