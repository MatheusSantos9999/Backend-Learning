"""
Demonstrates the Student, Teacher and Employee classes each imported from its own separate file.

Demonstra as classes Student, Teacher e Employee, cada uma importada de seu próprio arquivo separado.
"""

from rich import inspect, print
from employee import Employee
from student import Student
from teacher import Teacher


def main():
    """
    Instantiates Student, Teacher, and Employee from separate modules and inspects them.

    Instancia Student, Teacher e Employee de módulos separados e os inspeciona.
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

