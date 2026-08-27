""" Checks whether the user has reached military enlistment age based on their birth year """

birth_year = int(input('\nEnter your birth year: '))


if (2026 - birth_year) < 18:
    print('You are not yet old enough to enlist in the military')
    print(f'You still have {18 - (2026 - birth_year)} years left')

elif (2026 - birth_year) == 18:
    print('You can now enlist in the military')

elif (2026 - birth_year) > 18:
    print('The enlistment time has already passed')
    print(f'You are {(2026 - birth_year) - 18} years late')
