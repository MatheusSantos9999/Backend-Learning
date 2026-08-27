""" Imports a custom module to increase, decrease, double and halve a price. optionally showing formatted values """

import currency_functions_optional_format

price = float(input('\nEnter the price: '))
percentage = int(input('\nEnter the percentage: '))
condition = input('\nDo you want to see the formatted values? if yes enter [s], if no enter [n]: ').strip().lower()

if condition == 's':
    condition = True

print(f'\nThe value of $ {price:.2f} increased by {percentage} % is: {currency_functions_optional_format.increase(price, percentage, condition)}')
print(f'\nThe value of $ {price:.2f} decreased by {percentage} % is: {currency_functions_optional_format.decrease(price, percentage, condition)}')
print(f'\nDouble of $ {price:.2f} is: {currency_functions_optional_format.double(price, condition)}')
print(f'\nHalf of $ {price:.2f} is: {currency_functions_optional_format.half(price, condition)}')
