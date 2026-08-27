""" Generates the multiplication table for numbers entered by the user until they choose to stop """

while True:

    multiplier = -1

    number = int(input('\nEnter a number for the multiplication table: '))

    if number == -1:
        break
    
    length = int(input(f'Let\'s calculate the multiplication {length}. Up to which number do you want to go: '))

    for i in range (length + 1):

        multiplier += 1
        table_result = number * multiplier

        print(f'Multiplication table of {number}: {number} x {multiplier} = {table_result}')
    
