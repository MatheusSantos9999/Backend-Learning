"""
Registers students with their grades using **kwargs and calculates their pass/fail status.

Registra alunos com suas notas usando **kwargs e calcula a média e a situação de aprovação.
"""

import os


def clear_screen():
    """
    Clears the terminal screen.

    Limpa a tela do terminal.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def student_record(**kwargs):
    """
    Builds a student record dictionary and calculates their average and status.

    Constrói um dicionário de registro do aluno e calcula sua média e situação.

    Args:
        **kwargs: Arbitrary keyword arguments, expected to include 'student', 'first_grade' and 'second_grade'.

    Returns:
        dict: The student record including the calculated average and status.
    """

    average = (kwargs['first_grade'] + kwargs['second_grade']) / 2

    kwargs['average'] = average
    kwargs['status'] = 'Passed' if average >= 6.0 else 'Failed'

    return kwargs


school_data = []

while True:
    clear_screen()
    name = str(input('Enter the student name: ')).strip()

    try:
        grade1 = float(input('Enter the student first grade: '))
        grade2 = float(input('Enter the student second grade: '))
    except ValueError:
        print('\nInvalid grade!')
        input('Press Enter to continue...')
        continue

    current_record = student_record(student=name, first_grade=grade1, second_grade=grade2)

    school_data.append(current_record)

    while True:
        keep_going = str(input('\nEnter [y] to continue and [n] to stop: ')).lower().strip()
        if keep_going in 'yn':
            break
    if keep_going == 'n':
        break

clear_screen()
print("--- STUDENT RECORDS ---")
for student in school_data:
    print(student)
   







    


