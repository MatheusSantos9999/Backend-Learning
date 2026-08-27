""" Collects numbers from the user, sorts them in descending order, and checks for the number 5 """

number_list = []
count = 0

while True:

    number = int(input('\nEnter the number: '))

    count += 1

    number_list.append(number)

    keep_going = input('\nEnter [s] if you want to continue, or [n] if you want to stop: ').lower().strip()

    if keep_going == 'n':
        break

number_list.sort(reverse=True)

print(number_list)

print(f'{count} numbers were entered in the list')

if 5 in number_list:
    print('\nThe number 5 is in the list')
else:
    print('\nThe number 5 is not in the list')



