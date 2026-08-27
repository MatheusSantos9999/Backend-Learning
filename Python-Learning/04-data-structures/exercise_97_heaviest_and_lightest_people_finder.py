""" Registers people's names and weights, then finds who has the highest and lowest weight """

data = []
data_list = []

while True:

    name = (str(input('\nEnter your name: ')))
    weight = float(input('\nEnter your weight in KG: '))
    data_list.append([name, weight])
   
    keep_going = ''

    while keep_going != 's' and keep_going != 'n':
        keep_going = str(input('\nIf you want to continue press [s], if you want to stop press [n]: ')).lower().strip() 

    if keep_going == 'n':
        break

highest_weight = max(person[1] for person in data_list)
lowest_weight = min(person[1] for person in data_list)

heaviest = [person[0] for person in data_list if person[1] == highest_weight]

lightest = [person[0] for person in data_list if person[1] == lowest_weight]

print(f'A total of {len(data_list)} people were registered')
print(f'The people with the highest weight were: {heaviest} ; {highest_weight} KG')
print(f'The people with the lowest weight were {lightest} ; {lowest_weight} KG')






    