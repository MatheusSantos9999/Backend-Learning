""" Keeps asking until the user enters a valid gender (M or F) """

gender = ''

while gender != 'm' and gender != "f":
    gender = str(input('\nEnter your gender [M] for male and [F] for female: ')).lower().replace(" ","")

    if gender != 'm' and gender != 'f':
        print('Invalid, please enter again')