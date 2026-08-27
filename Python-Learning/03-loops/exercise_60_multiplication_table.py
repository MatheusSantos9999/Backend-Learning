""" Displays the multiplication table for a number entered by the user, up to a chosen multiplier """

number = int(input('\nEnter the number you want to see the multiplication table for: '))

multiplier = int(input('Enter up to which multiplier you want the table: '))

result = 0

for i in range (0, multiplier + 1, 1):

   result = number * i

   print(f'{number} * {i} = {result}')