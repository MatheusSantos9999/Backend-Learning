""" Finds the highest and lowest values entered by the user and their positions in a list """

number_list = []
highest_value = 0
lowest_value = 0


for i in range (0,5):

    
    number = int(input('\nEnter the value: '))
    number_list.append(number)

    if i == 0:
        highest_value = number
        lowest_value = number

    if number > highest_value:
        highest_value = number

    if number < lowest_value:
        lowest_value = number


print(f'\nThe highest value is {highest_value} and it is at position {number_list.index(highest_value)} ')
print(f'\nThe lowest value is {lowest_value} and it is at position {number_list.index(lowest_value)}')

