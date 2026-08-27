"""
#movie = {'title': 'Star Wars', 'year': 1977, 'director': 'George Lucas'}

#for k, v in movie.items():
    #print(f'The {k} is {v}')

#person = {'name ': 'Matheus', 'gender': 'M', 'age': 21 }
#print(f'\n {person["name"]} is {person["age"]} years old')
#print(person.keys())
#print(person.values())
#print(person.items())

#del person['gender']
#person['name'] = 'Geovanna'
#person['gender'] = 'F'
#person['age'] = '20'

#person['weight'] = 58.5

#for k in person.keys():
    #print(k)

#for v in person.values():
    #print(v)

#for k, v in person.items():
    #print(f'{k} = {v}')

#brazil = []
#state1 = {'state': 'Rio de Janeiro', 'abbreviation': 'RJ'}
#state2 = {'state': 'São Paulo', 'abbreviation': 'SP'}

#brazil.append(state1)
#brazil.append(state2)

#print(brazil[1]['abbreviation'])

state = dict()
brazil = list()

for i in range(0,3):
    state['state'] = str(input('\nEnter the State: '))
    state['abbreviation'] = str(input('\nEnter the abbreviation: ')) 

    brazil.append(state.copy())

for e in brazil:
    #print(e)
    #for k, v in e.items():
        #print(f'the field {k} has value {v}')
    for v in e.items():
        print(v, end=" ")
    print()
    """