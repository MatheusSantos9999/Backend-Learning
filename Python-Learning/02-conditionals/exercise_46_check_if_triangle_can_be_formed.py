""" Checks whether the three sides entered by the user can form a triangle """

side_a = int(input('Enter the first side of the triangle: '))
side_b = int(input('Enter the second side of the triangle: '))
side_c = int(input('Enter the third side of the triangle: '))


if (side_a + side_b > side_c) and (side_a + side_c > side_b ) and (side_b + side_c > side_a):
    print('It was possible to form a triangle')

else:
    print('It was not possible to form a triangle')