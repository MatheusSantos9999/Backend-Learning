""" Displays each digit of a 4-digit number according to its place value """

number = input('Enter a number: ')


print(f'unit: {number[3]}', f'ten: {(number[2])}', f'hundred: {(number[1])}', f'thousand: {(number[0])}', sep='\n')