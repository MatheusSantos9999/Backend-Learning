""" Checks the swimming category based on the age entered by the user """

age = int(input('\nEnter your age: '))


if age <= 9:
    print('Your swimming category is: Mirim')

elif age > 9 and age <= 14:
    print('Your swimming category is: Junior')

elif age > 14 and age <= 19:
    print('Your swimming category is: Youth')

elif age == 20:
    print('Your swimming category is: Senior')

else:
    print('Your swimming category is: Master')