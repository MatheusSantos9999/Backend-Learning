""" Sums the numbers entered by the users until a stop flag (999) is entered """
number = 0
total_sum = 0
counter = 0


while True:

    total_sum += number

    number = int(input('\nEnter any number (enter [999] to end the program)): '))

    if number != 999:

        counter += 1

    if number == 999:
        break


print(f'{counter} numbers were entered')
print(f'The total sum was {total_sum}')


