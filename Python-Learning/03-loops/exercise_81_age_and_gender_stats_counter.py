""" Counts how many people are over 21, how many are men, and how many women are under 40 """
adults_count = 0
men_count = 0
women_under_40_count = 0


while True:

    gender = input('\nAre you a man or a woman? [M/F]: ').lower()[0]
    age = int(input('\nEnter your age: '))

    if age >= 21:
        adults_count += 1

    if gender == 'm':
        men_count += 1

    if gender == 'f' and age < 40:
        women_under_40_count += 1

    keep_going = input('\nIf you want to continue enter [S], if you want to stop enter [N] ').lower()[0]

    if keep_going == 'n':
        break


print(f'There is a total of {adults_count} people over 21 years old')
print(f'There is a total of {men_count} men')
print(f'There is a total of {women_under_40_count} women under 40 years old')
