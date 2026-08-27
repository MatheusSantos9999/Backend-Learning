""" Plays odd or even against the computer, counting wins until the player loses """

from random import randint
from time import sleep

points = 0



while True:

  computer = randint(1,10)

  print('Let\'s play a game, just you and me...')
  sleep(2)


  choice = str(input('Choose odd or even: ')).lower()[0]


  if computer % 2 == 0:
    computer_choice = 'e'

  else:
    computer_choice = 'o'

  if computer_choice == choice:

    points += 1

  else:
    break
  
print(f'You achieved {points} wins')




