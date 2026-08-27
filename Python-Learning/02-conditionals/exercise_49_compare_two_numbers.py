""" Compares two numbers to check which is greater or if they are equal """

number1 = int(input('\nEnter the first number: '))
number2 = int(input('Enter the second number: '))


if number1 > number2:
    print(f'The first number: {number1} is greater than the second number: {number2}')

elif number2 > number1:
    print(f'The second number: {number2} is greater than the first number: {number1}')

else:
    print(f'The first number: {number1} and the second number: {number2} are equal')

