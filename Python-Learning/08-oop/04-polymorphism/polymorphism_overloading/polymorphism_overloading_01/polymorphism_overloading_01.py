"""
Demonstrates method overloading in Python using functools.singledispatchmethod to dispatch based on argument type.

Demonstra sobrecarga de métodos em Python usando functools.singledispatchmethod para despachar com base no tipo do argumento.
"""

from functools import singledispatchmethod


class Analyzer:
    """
    Analyzes input values by dispatching to type-specific handlers via singledispatchmethod.

    Analisa valores de entrada despachando para manipuladores específicos por tipo via singledispatchmethod.
    """

    @singledispatchmethod
    def analyzer(self, value):
        """
        Handles values whose types are not registered with a specific overload.

        Trata valores cujos tipos não estão registrados em uma sobrecarga específica.
        """
        print(f"Type of value {value} can't be determined")

    @analyzer.register
    def _(self, value: int):
        """
        Handles integer values by reporting that the value is an integer.

        Trata valores inteiros informando que o valor é um inteiro.
        """
        print(f'{value} is an integer')

    @analyzer.register
    def _(self, value: float):
        """
        Handles floating-point values by reporting that the value is a float.

        Trata valores de ponto flutuante informando que o valor é um float.
        """
        print(f'{value} is a float')

    @analyzer.register
    def _(self, value: str):
        """
        Handles string values by reporting that the value is a string.

        Trata valores de texto informando que o valor é uma string.
        """
        print(f'{value} is a str')

    @analyzer.register
    def _(self, value: tuple | list | dict):
        """
        Handles collection values (tuple, list, or dict) by printing their type name.

        Trata valores de coleções (tuple, list ou dict) exibindo o nome do seu tipo.
        """
        print(f'{value} is a {type(value).__name__}')
