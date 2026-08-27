""" Displays the first 10 terms of an arithmetic progression, then lets the user request more terms """

first_term = int(input('\nEnter the first term of the arithmetic progression: '))
common_difference = int(input('Enter the common difference of the arithmetic progression: '))
term = first_term
extra_terms = 0
counter = 1


for i in range (10):

        print(f'{counter}, {term}')
        term += common_difference
        counter += 1


while True:
    
    extra_terms = int(input('How many more terms do you want to show?: '))

    if extra_terms == 0:
        break

    for n in range (extra_terms):

        print(f'{counter}, {term}')
        term += common_difference
        counter += 1


    
        

