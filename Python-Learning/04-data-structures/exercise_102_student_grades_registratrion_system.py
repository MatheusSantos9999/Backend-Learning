""" Registers students with their grades, displays a report card, and allows looking up individual student grades """

student_matrix = []
report_card_matrix = []


while True:

    student_row = []
    report_card_row = []
    
    i = 0
    i += 1

    for _ in range(1,i+1):
        name = input('\nEnter the student name: ').strip()
        grade1 = float(input('\nEnter the student first grade: '))
        grade2 = float(input('\nEnter the student second grade: '))

        student_row.append(name)
        student_row.append(grade1)
        student_row.append(grade2)
        student_matrix.append(student_row)



        average = (grade1+grade2)/2

        report_card_row.append(name)
        report_card_row.append(average)
        report_card_matrix.append(report_card_row)


    keep_going = ''

    if keep_going != 's' and keep_going != 'n':
        keep_going = input('\nIf you want to continue press [s], if you want to stop press [n]: ').lower().strip()

    if keep_going == 'n':
        break

print(' No.        Name          Average')
print('---------------------------------')

for pos, data in enumerate(report_card_matrix):
    
    name = data[0]
    average = data[1]

    print(f' {pos},        {name},        {average}')


while True:

    print('To stop, enter 999')

    n = int(input('Which student do you want to see the grades of?: '))

    if 0 <= n < len(student_matrix):
        print('\nStudent: ', student_matrix[n][0])
        print('\nGrade 1: ', student_matrix[n][1])
        print('\nGrade 2: ', student_matrix[n][2])

    if n == 999:
        break




