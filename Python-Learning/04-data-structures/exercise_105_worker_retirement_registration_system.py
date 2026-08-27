""" Registers workers and shows how much time is left until retirement, if they haven't met the requirements yet"""

people_info = []

while True:
    name = str(input('\nEnter your name: '))
    birth_year = int(input('\nEnter your birth year: '))
    work_card = int(input('\n Work card [0 if none]: '))
    hiring_year = int(input('\nEnter your hiring year: '))
    salary = float(input('\nEnter your salary: '))

    age = 2026 - birth_year
    contribution_years = 2026 - hiring_year


    person_data = {
        'name': name,
        'age': age,
        'hiring_year': hiring_year,
    }

    if age >= 65 and contribution_years >= 30:
        person_data['retirement'] = 'Can already retire'
        people_info.append(person_data)
        

    else:
        person_data['retirement'] = 'Cannot retire yet'
        person_data['years_remaining'] = 65 - age
        person_data['remaining_contribution_years'] = 30 - contribution_years
        people_info.append(person_data)

    if work_card != 0:
        person_data['work_card'] = work_card

    keep_going = ''
    while keep_going != 's' and keep_going != 'n':
        keep_going = input('\nEnter [s] if you want to continue, enter [n] if you want to stop: ').lower().strip()

    if keep_going == 'n':
        break


for entry in people_info:
    for k,v in entry.items():
        print(f'{k} : {v}')
    