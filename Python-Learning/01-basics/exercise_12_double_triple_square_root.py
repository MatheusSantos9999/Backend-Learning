""" Receive a number and display its double, triple, and square root """

number = int(input('Enter a number: '))


print(f'The number {number:.2f} has double {number * 2:.2f}, triple {number * 3:.2f} and the square root of {number:.2f} is {pow(number, (1/2)):.2f}')
