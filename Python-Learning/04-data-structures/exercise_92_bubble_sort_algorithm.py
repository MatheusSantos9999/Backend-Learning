""" Sorts a list of numbers entered by the user using the bubble sort algorithm """

number_list = []

for i in range(0,5):
    number = int(input('\nEnter a number: '))

    number_list.append(number)

n = len(number_list)

for i in range(n):

    for j in range(0, n - i - 1):

        if number_list[j] > number_list[j + 1]:

            number_list[j], number_list[j + 1] = number_list[j + 1], number_list[j]


print(number_list)

