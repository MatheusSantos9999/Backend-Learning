""" Randomly shuffles the order of four students entered by the user """

import random

name1 = str(input('Enter the first student name: '))


name2 = str(input('Enter the second student name: '))


name3 = str(input('Enter the third student name: '))


name4 = str(input('Enter the fourth student name: '))

names = [name1,name2,name3,name4]

random.shuffle(names)

print(f'The presentation order will be: {names}')
