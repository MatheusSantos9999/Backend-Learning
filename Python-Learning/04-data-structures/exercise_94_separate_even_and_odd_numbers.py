""" Collects numbers from the user and separates them into even and odd lists """

number_list = []
even_list = []
odd_list = []


while True:

    number = int(input('\nEnter a number: '))

    number_list.append(number)

    if number % 2 == 0:
        even_list.append(number)

    else:
        odd_list.append(number)
    
    keep_going = ''

    while keep_going != 's' and keep_going != 'n':
        keep_going = input('\nTo continue enter [s], to stop enter [n]: ')

    if keep_going == 'n':
        break

print(f'The list has the following numbers: {number_list} ')
print(f'The list containing the even numbers has the following numbers: {even_list}')
print(f'The list containing the odd numbers has the following numbers: {odd_list}')
