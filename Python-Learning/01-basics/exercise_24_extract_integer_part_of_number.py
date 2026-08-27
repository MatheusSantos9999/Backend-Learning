""" Extracts and displays only the integer part of a number entered by the user """

from math import trunc

num = float(input('Enter a number: '))

print(f'The number entered was {trunc(num)}')
