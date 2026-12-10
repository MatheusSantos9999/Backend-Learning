"""
Demonstrates the Rating class by setting a grade and displaying the student's information.

Demonstra a classe Rating definindo uma nota e exibindo as informações do estudante.
"""

from rating import *
from rich import print, inspect


def main():
    """
    Creates a Rating instance, updates the grade via setter, and inspects the object.

    Cria uma instância de Rating, atualiza a nota via setter e inspeciona o objeto.
    """
    test = Rating('Peter', 'Mathematics')
    test.set_grade(9)
    print(f'Student: {test.name}, Grade: {test.get_grade()}, School Subject: {test.school_subject}')
    inspect(test, private= True)

if __name__ == "__main__":
    main()

    