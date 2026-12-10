"""
Demonstrates built-in polymorphism in Python using len() and the + operator across different data types.

Demonstra o polimorfismo nativo do Python usando len() e o operador + em diferentes tipos de dados.
"""


def main():
    """
    Prints examples of built-in polymorphic functions and operators on strings, lists, dicts, and integers.

    Imprime exemplos de funções e operadores polimórficos nativos em strings, listas, dicionários e inteiros.
    """
    print(len('Gustavo Guanabara'))
    print(len(['course', 'python']))
    print(len({'a': 'x', 'b': 'y'}))

    print(+5)
    print(4 + 5)
    print([1, 5] + [2, 4])
    print('poly' + 'morphism')


if __name__ == "__main__":
    main()
