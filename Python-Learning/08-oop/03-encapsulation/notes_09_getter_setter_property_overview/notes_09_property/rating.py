"""
Demonstrates the property pattern using @property, @grade.setter and @grade.deleter decorators.

Demonstra o padrão property usando os decoradores @property, @grade.setter e @grade.deleter.
"""

class Rating:
    """
    Represents a student's rating in a school subject, with a protected grade validated through a property.

    Representa a avaliação de um estudante em uma matéria escolar, com uma nota protegida e validada por uma property.
    """
    def __init__(self, name, school_subject, grade = 0):
        """
        Initializes the rating with student name, school subject, and protected grade.

        Inicializa a avaliação com nome do estudante, matéria escolar e nota protegida.
        """
        self.name = name
        self.school_subject = school_subject
        self._grade = grade # Protected Attribute (#)

    # Creating valid attribute
    @property
    def grade(self): #getter
        """
        Returns the student's grade.

        Retorna a nota do estudante.
        """
        return self._grade

    @grade.setter
    def grade(self, value): # setter
        """
        Sets the student's grade, validating it is between 0 and 10.

        Define a nota do estudante, validando que está entre 0 e 10.
        """
        if 0 <= value <= 10:
            self._grade = value
        else:
            print('Invalid Grade')

    @grade.deleter
    def grade(self):
        """
        Deletes the grade property. Currently does nothing.

        Deleta a property grade. Atualmente não faz nada.
        """
        pass

    