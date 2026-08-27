""" Counts how many people are adults or minors based on their birth year """

from datetime import date

current_year = date.today().year

adults = 0
minors = 0


for i in range (0, 7):

    birth_year = int(input('Enter your birth year: '))

    if current_year - birth_year >= 21:

        adults += 1

    else:

        minors += 1
    
print(f'In total there are {adults} people who have reached adulthood')
print(f'In total there are {minors} people who are still minors')



