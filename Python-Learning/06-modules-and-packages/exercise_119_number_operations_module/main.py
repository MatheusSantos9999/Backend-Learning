"""
Imports a custom module to calculate the factorial, double, and triple of a number entered by the user.

Importa um módulo personalizado para calcular o fatorial, o dobro e o triplo de um número informado pelo usuário.
"""

import useful_functions

num = int(input('\nEnter the number: '))
fact = useful_functions.factorial(num)
dbl = useful_functions.double(num)
tpl = useful_functions.triple(num)


print(f'\nThe factorial of {num} is {fact}')
print(f'\nThe double of {num} is {dbl}')
print(f'\nThe triple of {num} is {tpl}')
