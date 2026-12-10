"""
Demonstrates basic single inheritance: a Person superclass with Student, Teacher and Employee as subclasses.

Demonstra a herança simples básica: uma superclasse Person com Student, Teacher e Employee como subclasses.
"""

from rich import inspect, print


class Person:
    """
    Represents a generic person with a name and age.

    Representa uma pessoa genérica com nome e idade.
    """
    def __init__(self, name = "", age = 0):
        """
        Initializes the person with a name and age.

        Inicializa a pessoa com nome e idade.
        """
        self.name = name
        self.age = age

    def have_birthday(self):
        """
        Increases the person's age by one year.

        Aumenta a idade da pessoa em um ano.
        """
        self.age += 1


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

    
student = Student("Joseph", 17, "computer course", "IT01")
student.have_birthday()
student.register()
inspect(student, methods = True)

teacher = Teacher("Matthew", 37, "Biology", "master's degree")
teacher.have_birthday()
teacher.teach()
inspect(teacher, methods = True)

employee = Employee("Mary", 25, "manager", "administrative sector")
employee.have_birthday()
employee.clock_in()
inspect(employee, methods = True)

