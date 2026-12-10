"""
Demonstrates an abstract Person superclass, forcing subclasses to implement the study method.

Demonstra uma superclasse abstrata Person, forçando as subclasses a implementarem o método study.
"""

from abc import ABC, abstractmethod # Abstract Base Classes


class Person(ABC): # Now it's an abstract class
    """
    Represents an abstract person, requiring subclasses to implement study.

    Representa uma pessoa abstrata, exigindo que as subclasses implementem study.
    """
    def __init__(self, name = "", age = 0):
        """
        Initializes the abstract person with a name and age.

        Inicializa a pessoa abstrata com nome e idade.
        """
        self.name = name
        self.age = age

    def have_birthday(self):
        """
        Increases the person's age by one year.

        Aumenta a idade da pessoa em um ano.
        """
        self.age += 1

    @abstractmethod # By doing this, I ensure that Student, Teacher and Employee implement the study method 
    def study(self):
        """
        Represents how the person studies. Must be implemented by subclasses.

        Representa como a pessoa estuda. Deve ser implementado pelas subclasses.
        """
        pass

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

    def study(self):
        """
        Prints what course and class the student is studying in.

        Imprime em qual curso e turma o estudante está estudando.
        """
        print(f'{self.name} is studying {self.school_course} in the class {self.class_school}')


class Teacher(Person):
    """
    Represents a teacher, a person with a specialty and academic level.

    Representa um professor, uma pessoa com uma especialidade e nível acadêmico.
    """
    def __init__(self, name, age, specialty, level):
        """
        Initializes the teacher with personal details, specialty, and academic level.

        Inicializa o professor com dados pessoais, especialidade e nível acadêmico.
        """
        super().__init__(name, age)
        self.specialty = specialty
        self.level = level

    def teach(self):
        """
        Prints a message announcing the teacher is beginning to teach.

        Imprime uma mensagem anunciando que o professor está começando a ensinar.
        """
        print(f'Teacher {self.name} begins teaching')

    def study(self):
        """
        Prints the teacher's area of specialty.

        Imprime a área de especialidade do professor.
        """
        print(f'{self.name} is a specialist in {self.specialty}')


class Employee(Person):
    """
    Represents an employee, a person with a position and sector.

    Representa um funcionário, uma pessoa com um cargo e setor.
    """
    def __init__(self, name, age, position, sector):
        """
        Initializes the employee with personal details, position, and sector.

        Inicializa o funcionário com dados pessoais, cargo e setor.
        """
        super().__init__(name, age)
        self.position = position
        self.sector = sector

    def clock_in(self):
        """
        Prints a message confirming the employee has clocked in.

        Imprime uma mensagem confirmando que o funcionário bateu o ponto.
        """
        print(f'{self.name} just clocked in')

    def study(self):
        """
        Prints the sector the employee specializes in.

        Imprime o setor em que o funcionário se especializa.
        """
        print(f'{self.name} specializes in {self.sector}')
