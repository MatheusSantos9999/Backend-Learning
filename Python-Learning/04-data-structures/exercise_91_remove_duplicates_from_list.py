""" Removes duplicate numbers entered by the user and displays them sorted """

number_list = []


while True:

    number = int(input('\nEnter a number: '))

    number_list.append(number)

    keep_going = input('\nIf you want to continue press [s], if you want to stop press [n] ').lower().strip()

    if keep_going == 'n':
        break

unique_list = list(set(number_list))
        
unique_list.sort()

print(f'The list with no duplicate values is {unique_list}')

