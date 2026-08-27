""" Plays rock, paper, scissors against the computer in a loop, keeping score until the user chooses to stop """

import random

x = 's'
user_score = 0
computer_score = 0

while x == 's':

    print('\nLet\'s play rock, paper, scissors')
    print('Choose rock, paper, or scissors')

    
    user_choice = input('\n').lower()

   
    options = ['rock','paper','scissors']
    computer_choice = random.choice(options)

    
    print(f'Computer chose: {computer_score}')

    
    if computer_choice == user_choice:
        print('It was a tie!')
    
    if (user_choice == 'rock') and (computer_choice == 'paper') or \
         (user_choice == 'paper') and (computer_choice == 'rock') or \
         (user_choice == 'scissors') and (computer_choice == 'scissors'):

            print('You won')

            user_score += 1
    
    else:
         print('You lost')

         computer_score += 1
    
    
    print(f'The score is: User {user_score} x Computer {computer_score}')

    
    x = input('\nPress [s] if you want to keep playing or [n] to stop: ').lower()