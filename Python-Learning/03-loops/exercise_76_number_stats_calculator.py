""" Calculates the highest, lowest, and average of numbers entered by the user until they choose to stop """

number = 0
counter = 0
total_sum = 0
highest = 0
lowest = 0
average = 0


while True:

    number = float(input('Enter the first number: '))

    counter += 1

    total_sum += number

    if counter == 1:
        highest = lowest = number

    else:
        if number > highest:
            highest = number

        if number < lowest:
            lowest = number

    average = total_sum/counter
    
    keep_going = str(input('If you want to continue press [s], if you want to stop enter [n] ')).lower().strip()

    if keep_going == 'n':
        break


print(f'The highest number entered was {highest:.2f}')
print(f'The lowest number entered was {lowest:.2f}')
print(f'The average of the number is {average:.2f}')