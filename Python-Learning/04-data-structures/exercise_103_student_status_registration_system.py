""" Registers students with their grades and stores their pass/fail status based on the average """

student_status = dict()
status_list = list()

while True:

    name = str(input('\nEnter the student name: ')).strip()
    grade1 = float(input('\nEnter the student grade: '))
    grade2 = float(input('\nEnter the student second grade: '))

    average = (grade1+grade2)/2

    if average >= 6.0:
        student_status['student'] = name
        student_status['average'] = average
        student_status['status'] ='Passed'
        status_list.append(student_status.copy())

    else:

       student_status['student'] = name
       student_status['average'] = average
       student_status['status'] = 'Failed'
       status_list.append(student_status.copy())

    
    keep_going = ''

    while keep_going != 's' and keep_going != 'n':
        keep_going = str(input('\nTo continue enter [s], to stop enter [n]: '))

    if keep_going == 'n':
        break

for dictionary in status_list:
   
    for k, v in dictionary.items():
        print(f'\n {k} : {v}', end=" ")
    print()



    