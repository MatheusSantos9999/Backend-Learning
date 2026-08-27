""" Randomly picks one student's name out of four entered by the user """

import random


name1 = str(input('Enter the first student name: '))

name2 = str(input('Enter the second student name: '))

name3 = str(input('Enter the third student name: '))

name4 = str(input('Enter the fourth student name: '))

print(f'The chosen student was: {random.choice((name1,name2,name3,name4))}')


