"""
Demonstrates the Student, Teacher and Employee classes inheriting from the abstract Person class.

Demonstra as classes Student, Teacher e Employee herdando da classe abstrata Person.
"""

from rich import inspect, print
from person import Student, Teacher, Employee


def main():
    """
    Instantiates Student, Teacher, and Employee objects and inspects their attributes and methods.

    Instancia objetos Student, Teacher e Employee e inspeciona seus atributos e métodos.
    """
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

if __name__ == "__main__":
    main()

