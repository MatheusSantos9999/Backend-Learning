""" Registers 3 people's names and ages, then checks how many are adults or minors """

'''test = list()
test.append('Gustavo')
test.append(40)
people = list()
people.append(test[:])
test[0] = 'Maria'
test[1] = 22
people.append(test[:])
print(people)'''

'''people = [['joao', 19], ['maria', 22], ['lucas', 33], ['cleide', 24]]
#print(people[2][1])
for p in people:
    print(f'{p[0]} is {p[1]} years old')'''

people = list()
data = list()
total_adults = total_minors = 0

for c in range (0, 3):
    data.append(str(input('Name: ')))
    data.append(int(input('Age: ')))
    people.append(data[:])
    data.clear()

for p in people:
    if p[1] > 21:
        print(f'{p[0]} is an adult')
        total_adults += 1
    else:
        print(f'{p[0]} is a minor')
        total_minors += 1

print(f'We have {total_adults} adults and {total_minors} minors')
