""" Calculates the wall area and the amount of paint needed to paint it """

width = float(input('Enter the width of your wall (in meters): '))
height = float(input('Enter the height of your wall (in meters) '))

print(f' Your wall has an area of {width * height} square meters and will need {(width * height)/2} liters of paint')
