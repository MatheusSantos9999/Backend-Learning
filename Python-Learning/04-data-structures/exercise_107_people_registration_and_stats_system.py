""" Registers people, shows their data, and identifies who is female and who is an adult"""

women_list = []
people_list = []
adults_list = []
registered_people = age_sum = average_age = 0


while True:
    name = str(input('\nEnter your name: ')).strip()
    age = int(input('\nEnter your age: '))
    
    gender = ''
    while gender != 'f' and gender != 'm':
        gender = str(input('\nEnter your gender: [M] for male and [F] for female: ')).lower()
        if gender == 'f' or gender == 'm':
            break

    registered_people += 1
    age_sum += age
    average_age = age_sum/registered_people

    person_data = {
        'name': name,
        'age': age,
        'gender': gender
    }
    people_list.append(person_data)


    if gender == 'f':
        women_list.append(name)

    if age >= 18:

        adult_data = {
            'name': name,
            'gender': gender,
            'age': age
        }
    

        adults_list.append(adult_data)

    keep_going = ''
    while keep_going != 's' and keep_going != 'n':
        keep_going = input('\nEnter [s] to continue or [n] to stop: ').lower()
    
    if keep_going == 'n':
        break

print(f'\nThe total number of registered people was: {registered_people}')
print(f'\nThe average age was {average_age}')
print(f'\nThe registered women were: {women_list}')

print('\nThe registered people were: ')

for data in people_list:
    for k, v in data.items():
        print(f'{k} : {v}')
    print()

print('\n The people who are adults are: ')

for data in adults_list:
    for k, v in data.items():
        print(f'{k} : {v}')
    print()






