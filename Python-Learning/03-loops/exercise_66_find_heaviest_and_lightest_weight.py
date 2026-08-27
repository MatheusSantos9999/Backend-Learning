""" Asks 5 different users for their weight and finds the heaviest and lightest """

heaviest_weight = 0
lightest_weight = 0


for users in range (0,5):

    weight = float(input('Enter how much you weigh: '))

    if users == 0:
        heaviest_weight = weight
        lightest_weight = weight

    else:
        if weight > heaviest_weight:
            heaviest_weight = weight

        if weight < lightest_weight:
            lightest_weight = weight


    
    
    

print(f'The heaviest weight is {heaviest_weight:.2f}')
print(f'The lightest weight is {lightest_weight:.2f}')

    
