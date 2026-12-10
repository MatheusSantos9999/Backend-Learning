"""
Demonstrates the Student class by creating students, adding a new course, and inspecting the objects.

Demonstra a classe Student criando estudantes, adicionando um novo curso e inspecionando objetos.
"""

from student import Student
from rich import inspect


def main():
    """
    Creates Student instances, tests course assignment, and inspects their attributes and methods.

    Cria instâncias de Student, testa a atribuição de curso e inspeciona seus atributos e métodos.
    """
    student1 = Student('Mary', 2003, 'ADM')
    student1.add_course('ADM')
    student1.course = 'ADM'
    student2 = Student('Peter', 2007, 'ADM')
    print(student1.__dict__)
    inspect(student1, methods = True, private = True)
    inspect(student2, methods = True, private = True)

if __name__ == "__main__":
    main()

    