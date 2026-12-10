"""
Provides a function to display a formatted summary table of a price and its variations.

Fornece uma função para exibir uma tabela de resumo formatada de um preço e suas variações.
"""

from ..calculations import calculation_functions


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
    double_text = f'Double the Price: $ {calculation_functions.double(price):.2f}'
    half_text = f'Half the Price: $ {calculation_functions.half(price):.2f}'
    increase_text = f'{increase_percentage}% increase: $ {calculation_functions.increase(price, increase_percentage):.2f}'
    decrease_text = f'{decrease_percentage}% decrease: $ {calculation_functions.decrease(price, decrease_percentage):.2f}'

    print(f'{40 * "-"}',
            f'{text.center(40)}',
            f'{40 * "-"}',
            f'{price_text.center(40)}',
            f'{double_text.center(40)}',
            f'{half_text.center(40)}',
            f'{increase_text.center(40)}',
            f'{decrease_text.center(40)}', sep='\n')