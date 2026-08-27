""" Calculates the sine, cosine and tangent of an angle using the opposite and adjacent of a right triangle """

from math import pow

from math import sqrt


opposite_side = float(input('Enter the length in cm of the opposite side: '))

adjacent_side = float(input('Enter the length in cm of the adjacent side: '))

hypotenuse_value = sqrt((pow(opposite_side,2)) + (pow(adjacent_side,2)))


print(f'The sine value is: {opposite_side/hypotenuse_value:.2f} \n' 
      f'The cosine value is: {adjacent_side/hypotenuse_value:.2f} \n'  
      f'The tangent value is: {opposite_side/adjacent_side:.2f} \n')
