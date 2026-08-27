""" Sums the numbers entered by the user and counts how many were entered, until a stop flag (999) is entered """

number = 0
total_sum = 0
number_count = 0


while True:

    number = int(input('\nEnter a number ([enter [999] to stop the program]): '))

    if number == 999:
        break

    total_sum += number

    number_count += 1


print(f'The total sum of all numbers was: {total_sum}')
print(f'The amount of numbers entered was {number_count}')
