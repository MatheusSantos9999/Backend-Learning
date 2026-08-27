""" Displays a menu to add, multiply, compare, replace, or exit with two numbers """

number1 = float(input('Enter the first number: '))
number2 = float(input('Enter the second number: '))


while True:

    choice = str(input('\nEnter [1] if you want to add numbers' \
                          '\nEnter [2] if you want to multiply the numbers' \
                          '\nEnter [3] if you want to see which number is greater' \
                          '\nEnter [4] if you want to enter new numbers'\
                          '\nEnter [5] if you want the program to end: '))

    if choice == '1':
        print(f'\nThe sum of {number1} and {number2} is {number1+number2:.2f}')

    if choice == '2':
        print(f'\nThe multiplication of {number1} and {number2} is {number1*number2:.2f}')

    if choice == '3':
        if number1 > number2:
            print(f'\nThe first number {number1:.2f} is greater than the second {number2:.2f}')

        elif number2 > number1:
            print(f'\nThe second number {number2:.2f} is greater than the first {number1:.2f}')

    if choice == '4':
        number1 = float(input('\nEnter the first number: '))
        number2 = float(input('\nEnter the second number: '))

    if choice == '5':
        print('\nProgram ended!')
        break
             

            


    