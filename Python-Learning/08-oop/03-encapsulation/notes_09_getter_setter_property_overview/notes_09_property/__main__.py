"""
Demonstrates the Rating class by setting a grade through the property and displaying the student's information.

Demonstra a classe Rating definindo uma nota através da property e exibindo as informações do estudante.
"""

from rating import Rating
from rich import print, inspect


def main():
    """
    Creates a Rating instance, sets the grade via the property, and inspects the object.

    Cria uma instância de Rating, define a nota através da property e inspeciona o objeto.
    """
    test = Rating('Peter', 'Mathematics')
    test.grade = 10
    print(f'Student: {test.name}, Grade: {test.grade}, School Subject: {test.school_subject}')
    inspect(test, private= True, methods= True)

if __name__ == "__main__":
    main()

    