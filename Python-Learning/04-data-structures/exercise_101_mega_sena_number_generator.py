""" Generates random Mega-Sena number combinations based on how many games the user wants """

from random import randint

result_matrix = []

numbers_of_results = int(input('\nHow many Mega-Sena games do you want to generate: '))

for _ in range (numbers_of_results):
    rows = []

    for j in range(0,6):
        computer_numbers = randint(0,60)
        rows.append(computer_numbers)
    result_matrix.append(rows)

print('\nThe generated numbers were: ')

i = 0

for row in result_matrix:
    i += 1
    print(f'round {i}: '," ".join([f"{num:3}" for num in row]))

    


