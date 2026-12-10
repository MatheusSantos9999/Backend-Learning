"""
Imports a custom module to increase, decrease, double, and halve a formatted price entered by the user.

Importa um módulo personalizado para aumentar, diminuir, dobrar e dividir pela metade um preço formatado informado pelo usuário.
"""

import currency_functions_formatted

price = float(input('\nEnter the price: '))
percentage = int(input('\nEnter the percentage: '))

print(f'\nThe value of $ {price:.2f} increased by {percentage} % is: {currency_functions_formatted.increase(percentage, price)}')
print(f'\nThe value of $ {price:.2f} decreased by {percentage} % is: {currency_functions_formatted.decrease(percentage, price)}')
print(f'\nDouble of $ {price:.2f} is: {currency_functions_formatted.double(price)}')
print(f'\nHalf of $ {price:.2f} is: {currency_functions_formatted.half(price)}')