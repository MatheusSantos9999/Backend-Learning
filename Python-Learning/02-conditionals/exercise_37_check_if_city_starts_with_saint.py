""" Checks whether the city name entered by the user starts with "Saint" """

city_name = input('Enter the city name: ').strip()


index0 = city_name.split()[0]


first_word = index0.upper()


if ({'SAINT' in first_word}):
    print('Your city name starts with Saint')
else:
    print('Your city name does not start with Saint')
