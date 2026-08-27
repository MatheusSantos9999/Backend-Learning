""" Converts a number to binary, octal or hexadecimal based on the user's choice """

number = int(input('\nEnter a number: '))
print('Choose the conversion base for the number will enter: ')
converter = int(input('Select [1] for binary, [2] for octal, [3] for hexadecimal: '))


if converter == 1:
    print(bin(number))
    
elif converter == 2:
    print(oct(number))

elif converter == 3:
    print(hex(number))