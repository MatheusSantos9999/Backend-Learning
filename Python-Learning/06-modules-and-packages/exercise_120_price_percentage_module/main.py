"""
Imports a custom module to increase, decrease, double, and halve a price entered by the user.

Importa um módulo personalizado para aumentar, diminuir, dobrar e dividir pela metade um preço informado pelo usuário.
"""

import currency_functions

price = float(input('Enter the price: '))
percentage = int(input('Enter the percentage: '))

print(f'The value of $ {price:.2f} increased by {percentage} % is $ {currency_functions.increase(percentage, price):.2f}')
print(f'The value of $ {price:.2f} decreased by {percentage} % is $ {currency_functions.decrease(percentage, price):.2f}')
print(f'Double of $ {price:.2f} is $ {currency_functions.double(price):.2f}')
print(f'Half of $ {price:.2f} is $ {currency_functions.half(price):.2f}')