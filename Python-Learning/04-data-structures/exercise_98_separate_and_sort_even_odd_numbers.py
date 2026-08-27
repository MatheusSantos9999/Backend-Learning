""" Collects 8 numbers from the user, separates them into even and odd, and sorts both lists """

number_list = []
even_list = []
odd_list = []

for i in range(0,8):
   
    number = int(input('\nEnter the number: '))

    if number % 2 == 0:
        even_list.append(number)

    else:
        odd_list.append(number)

even_list.sort()
odd_list.sort()
     
number_list = [even_list, odd_list]

print(f'The even numbers are: {number_list[0]}')
print(f'The odd numbers are: {number_list[1]}')