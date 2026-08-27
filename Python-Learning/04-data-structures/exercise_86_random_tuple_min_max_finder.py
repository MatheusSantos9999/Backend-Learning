""" Generates 6 random numbers stored in a tuple and finds the highest and lowest among them"""

from random import randint


number_tuple = (

    )


lowest_number = 0
highest_number = 0


for i in range (0,6):

    number = randint(0,6)

    number_tuple = number_tuple + (number,)

    if i == 0:
        highest_number = number
        lowest_number = number

    
    if number > highest_number:
        highest_number = number

    if number < lowest_number:
        lowest_number = number
    



print(number_tuple)
print(highest_number)
print(lowest_number)


