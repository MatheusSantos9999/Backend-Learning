""" Calculates the hypotenuse length of a right triangle using the opposite and adjacent sides """

from math import pow 

from math import sqrt


opposite_side = float(input('Enter the length of the opposite side in cm: '))

adjacent_side = float(input('Enter the length of the adjacent side in cm: '))

print(f'The hypotenuse length is {sqrt((pow(opposite_side,2)) + (pow(adjacent_side,2))):.2f} ')