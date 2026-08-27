""" Receive two numbers and display the results of different mathematical operations """

number1 = int(input('Enter the first number: '))
number2 = int(input('Enter the second number: '))

sum_result = number1 + number2
subtraction = number1 - number2
division = number1 / number2
multiplication = number1 * number2
exponentiation = number1 ** number2
integer_division = number1 // number2
remainder = number1 % number2

print(f'The sum between {number1} and {number2} is {sum_result}, the subtraction result is {subtraction}, and the division result is {division}')
print(f'The multiplication result is {multiplication}, the exponentiation is {exponentiation}, the integer division {integer_division}, and the remainder is {remainder} ')


