""" Stores 5 numbers in a tuple and analyzes occurrences, position, and even numbers """

number_tuple = ()

even_tuple = ()

counter = 0
even_number = 0
number = 0


for i in range (0,5):

    number = int(input('\nEnter a number: '))

    number_tuple = number_tuple + (number,)

    if number == 9:
        counter += 1

    if number % 2 == 0:
        even_number = number
        even_tuple = even_tuple + (number,)


print(f'\nThe number 9 appeared: {counter} time(s)')
print(f'\nThe first number 3 was entered at position: {(number_tuple.index(3))}')
print(f'\nThe even numbers entered were: {even_tuple}')
