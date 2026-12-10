"""
Provides a function to display a formatted price summary table, optionally using a comma as the decimal separator.

Fornece uma função para exibir uma tabela de resumo de preço formatada, usando opcionalmente vírgula como separador decimal.
"""


def data_table(price, increase_percentage, decrease_percentage, double, half, increase, decrease, condition):
    """
    Creates a table containing the complete summary of a value.

    Cria e exibe uma tabela contendo o resumo completo de um valor.

    Args:
        price (float): The original value.
        increase_percentage (float): The increase percentage.
        decrease_percentage (float): The decrease percentage.
        double (float): The doubled value.
        half (float): Half of the value.
        increase (float): The value after the percentage increase.
        decrease (float): The value after the percentage decrease.
        condition (bool): True to display the numbers with a comma, False to display them with a period.

    Returns:
        None
    """

    text = 'Value Summary'
    price_text = f'Analyzed Price: $ {price:.2f}'
    double_text = f'Double the Price: $ {double:.2f}'
    half_text = f'Half the Price: $ {half:.2f}'
    increase_text = f'{increase_percentage:.2f}% increase: $ {increase:.2f}'
    decrease_text = f'{decrease_percentage:.2f}% decrease: $ {decrease:.2f}'


    if condition == True:

        print(f'{40 * "-"}',
              f'{text.center(40)}',
              f'{40 * "-"}',
              f'{price_text.center(40)}'.replace('.',','),
              f'{double_text.center(40)}'.replace('.',','),
              f'{half_text.center(40)}'.replace('.',','),
              f'{increase_text.center(40)}'.replace('.',','),
              f'{decrease_text.center(40)}'.replace('.',','), sep='\n')
    
    else:

        print(f'{40 * "-"}',
              f'{text.center(40)}',
              f'{40 * "-"}',
              f'{price_text.center(40)}',
              f'{double_text.center(40)}',
              f'{half_text.center(40)}',
              f'{increase_text.center(40)}',
              f'{decrease_text.center(40)}', sep='\n')