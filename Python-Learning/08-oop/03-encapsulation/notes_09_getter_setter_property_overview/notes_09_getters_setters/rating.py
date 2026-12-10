"""
Demonstrates the traditional getter/setter pattern using explicit get_grade() and set_grade() methods.

Demonstra o padrão tradicional de getter/setter usando métodos explícitos get_grade() e set_grade().
"""

class Rating:
    """
    Represents a student's rating in a school subject, with a protected grade validated through setter methods.

    Representa a avaliação de um estudante em uma matéria escolar, com uma nota protegida validada por métodos setter.
    """
    def __init__(self, name, school_subject, grade = 0):
        """
        Initializes the rating with student name, school subject, and protected grade.

        Inicializa a avaliação com nome do estudante, matéria escolar e nota protegida.
        """
        self.name = name
        self.school_subject = school_subject
        self._grade = grade # Protected Attribute

    #Access Method
    def get_grade(self): # Getter Method
        """
        Returns the student's grade.

        Retorna a nota do estudante.
        """
        return self._grade

    def set_grade(self, value): # Setter Method
        """
        Sets the student's grade, validating it is between 0 and 10.

        Define a nota do estudante, validando que está entre 0 e 10.
        """
        if 0 <= value <= 10:
            self._grade = value
        else:
            print('Invalid Grade')

