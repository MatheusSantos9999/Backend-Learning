""" Calculates the first 10 terms of an arithmetic progression """

first_term = int(input('\nEnter the first term of the arithmetic progression: '))
ratio = int(input('Enter the common difference of the arithmetic progression: '))

term = first_term 


for i in range (1, 11, 1):

    print(f'{i}º termo = {term}')

    term += ratio