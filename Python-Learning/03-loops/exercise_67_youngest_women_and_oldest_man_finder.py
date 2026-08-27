""" Counts women under 20 years old and finds the oldest man among the people entered """

counter = 0
oldest_age = 0
oldest_name = ''


for i in range (0,4):

    age = int(input('\nWhat is your age: '))
    name = input('What is your name: ')
    gender = input('What is your gender?: ').lower().replace(" ","")

   
    if gender == "female" and age < 20:
        count+=1

    if gender == "male":
        if oldest_age == 0:
            oldest_age = age
            oldest_name = name
    
        elif age > oldest_age:
            oldest_age = age
            oldest_name = name


print(f'The number of woman under 20 years old is {count}')
print(f'The oldest man is {oldest_name} and he is {oldest_age} years old')
