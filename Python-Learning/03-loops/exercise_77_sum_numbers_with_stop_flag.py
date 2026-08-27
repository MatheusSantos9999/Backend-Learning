""" Sums the numbers entered by the user until a stop flag (999) is entered """

number = 0
total_sum = 0

while True:
    number = int(input('Enter a number: '))

    if number == 999:
        break

    total_sum += number

print(total_sum)