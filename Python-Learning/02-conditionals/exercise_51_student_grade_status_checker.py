""" Checks the student's status (approved, retake, or failed) based on the average of two grades """

first_grade = float(input('\nEnter the student first grade: '))
second_grade = float(input('Enter the student second grade: '))


average = (first_grade + second_grade)/2


if average >= 7.0:
    print(f'The student has an average of: {average} and passed')

elif average >= 5.0 and average <= 6.9:
    print(f'The student has an average: {average} and is on retake')

else:
    print(f'The student has an average of: {average} and failed')