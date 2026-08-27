""" Checks whether the year entered by the user is a leap year """

year = int(input('\n Enter the year to check if it is a leap year: '))


if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print('The year is a leap year')
else:
    print('The year is not a leap year') 
