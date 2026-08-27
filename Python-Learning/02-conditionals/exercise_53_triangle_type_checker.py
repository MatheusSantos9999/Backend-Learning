""" Checks whether three sides can form a triangle and, if so, identifies its type """

side_a = int(input('Enter the first side of the triangle: '))
side_b = int(input('Enter the second side of the triangle: '))
side_c = int(input('Enter the third side of the triangle: '))


if (side_a + side_b > side_c) and (side_a + side_b > side_c) and (side_b + side_c > side_a):
    print('It was possible to form a triangle')

    if side_a == side_b == side_c:
        print('And the triangle is equilateral')

    elif (side_a == side_b)  or (side_a == side_c)  or (side_b == side_c):
        print('And it is an isosceles triangle')

    else:
        print('It is a scalene triangle')

else:
    print('It was not possible to form a triangle')