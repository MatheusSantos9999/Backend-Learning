"""
Creates an abstract Person class and a Student subclass, demonstrating encapsulation with validated properties.

Cria uma classe abstrata Person e uma subclasse Student, demonstrando encapsulamento com propriedades validadas.
"""

from abc import ABC
from datetime import date


class Person(ABC):
    """
    Represents an abstract person with a name and a validated birth year, calculating age automatically.

    Representa uma pessoa abstrata com nome e ano de nascimento validado, calculando a idade automaticamente.
    """
    def __init__(self, name:str, birth:int):
        """
        Initializes the person with a name and a validated birth year.

        Inicializa a pessoa com um nome e um ano de nascimento validado.
        """
        self._name = name
        self._birth = None
        self.birth = birth

 
    @property
    def birth(self):
        """
        Returns the person's birth year.

        Retorna o ano de nascimento da pessoa.
        """
        return self._birth


    @birth.setter
    def birth(self, year):
        """
        Sets the birth year, validating it is between 1900 and the current year.

        Define o ano de nascimento, validando que está entre 1900 e o ano atual.
        """
        if 1900 <= year <= date.today().year:
            self._birth = year
        else:
            raise ValueError(f'Year {year} is invalid')


    @property
    def age(self):
        """
        Calculates and returns the person's current age based on the birth year.

        Calcula e retorna a idade atual da pessoa com base no ano de nascimento.
        """
        return date.today().year - self._birth

    @age.setter
    def age(self, value):
        """
        Blocks any attempt to set the age directly.

        Bloqueia qualquer tentativa de definir a idade diretamente.
        """
        raise PermissionError('This is not permitted, to change age, change the birth year')
        
    
class Student(Person):
    """
    Represents a student, a person enrolled in an official course.

    Representa um estudante, uma pessoa matriculada em um curso oficial.
    """
    official_courses = ['ACCT', 'BS', 'ADM', 'ENG']

    def __init__(self, name:str, birth:int, course):
        """
        Initializes the student with name, birth year, and a validated official course.

        Inicializa o estudante com nome, ano de nascimento e um curso oficial validado.
        """
        super().__init__(name, birth)

        self._course = None
        self.course = course
        
    @property
    def course(self):
        """
        Returns the student's course.

        Retorna o curso do estudante.
        """
        return self._course

    @course.setter
    def course(self, course):
        """
        Sets the student's course, validating it exists in the official courses list.

        Define o curso do estudante, validando que ele existe na lista de cursos oficiais.
        """
        if course not in Student.official_courses:
            self._course = None
            raise ValueError('This course is not in the official list')
        else:
            self._course = course

    def add_course(self, course: str = None):
        """
        Adds a new course to the official courses list, if it doesn't already exist and has valid length.

        Adiciona um novo curso à lista de cursos oficiais, se ele ainda não existir e tiver um tamanho válido.
        """
        course = course.strip().upper()

        if course in Student.official_courses:
            raise ValueError('This course has already been added')

        if 1 < len(course) < 5:
            Student.official_courses.append(course)
        else:
            raise ValueError(f'Name {course} is not a valid name for a course')

        