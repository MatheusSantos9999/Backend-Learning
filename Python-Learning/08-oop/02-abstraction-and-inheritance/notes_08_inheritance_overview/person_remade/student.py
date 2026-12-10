"""
Represents the Student subclass in its own file, importing Person from another module.

Representa a subclasse Student em seu próprio arquivo, importando Person de outro módulo.
"""

from person import Person


# Inheritance relation: Subclass (Student/Teacher/Employee) -> Superclass (Person)
class Student(Person):
    """
    Represents a student, a person enrolled in a school course and class.

    Representa um estudante, uma pessoa matriculada em um curso e turma escolar.
    """
    def __init__(self, name, age, school_course, class_school):
        """
        Initializes the student with personal details, course, and school class.

        Inicializa o estudante com dados pessoais, curso e turma escolar.
        """
        super().__init__(name, age)
        self.school_course = school_course
        self.class_school = class_school

    def register(self):
        """
        Registers the student, printing a confirmation message.

        Registra o estudante, imprimindo uma mensagem de confirmação.
        """
        print(f'The student {self.name} did the register')

        