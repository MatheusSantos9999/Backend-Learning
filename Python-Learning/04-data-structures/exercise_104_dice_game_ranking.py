""" Simulates a dice game where players roll and the results are ranked to determine the winner """

from random import randint

dice_list = []

for _ in range (0,4):
    name = str(input('\nEnter your name: '))

    roll_dice = 0
    while roll_dice != 1:
        roll_dice = int(input('\nEnter [1] to roll the dice: '))

        if roll_dice == 1:
            break
    
    if roll_dice == 1:
        dice = {
                'name': name,
                'rolled': randint(1,6)
        }
        dice_list.append(dice)
    

n = len(dice_list)
for i in range(n):
    for j in range (0, n - i - 1):
        if dice_list[j]['rolled'] < dice_list[j+1]['rolled']:
            dice_list[j], dice_list[j+1] = dice_list[j+1], dice_list[j]

x = 0
for entry in dice_list:
    x += 1
    for k, v in entry.items():
        print(f'{x}º place, {k} : {v}', end=" ")
    print()

        



