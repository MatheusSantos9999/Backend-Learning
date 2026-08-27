""" Sums the odd numbers that are multiples of 3 """

number = 0

for i in range (0,500,3):

    if i % 2 == 1:
        
        number += i

print(number)