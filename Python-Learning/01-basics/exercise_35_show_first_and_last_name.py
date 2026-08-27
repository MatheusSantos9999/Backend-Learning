""" Displays the user's first and last name """

name = input('Enter your full name: ').strip()


print(f'Your first name is: {name.split()[0]} ')

print(f'And your last name is: {name.split()[-1]} ')