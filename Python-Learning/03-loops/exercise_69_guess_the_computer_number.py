""" Keeps generating a random number until it matches the player's guess, counting the attempts needed """

import random
from time import sleep
attempts = 0
computer_choice = (1,10)
player = 0


while player != computer_choice:
    player = int(input('\nEnter a number from 1 to 10: '))

    print('\nLet\'s see if you\'ll get it right...')

    sleep(1)

    computer_choice = random.randint(1,10)

    print(f'\nThe computer chose the number {computer_choice}')


    if computer_choice != player:
        attempts += 1
        


print(f'You needed {attempts} attempts to beat the computer')
        