""" Checks if the user's guess matches a randomly generated number between 0 and 5 """

from random import randint


number = int(input('\n Enter a number from 1 to 5: '))
print('Let\'s see if you\'ll get it right... ')


if number < 0 or number > 5:
    print('\033[31mPlease enter a valid number')
    number = int(input('Enter a number from 1 to 5 again: '))

    drawn_number = randint(0, 5)

    if drawn_number == number:
        print(f'The drawn number was {drawn_number} and you got it right')
else:
    print('You are terrible, try again later')