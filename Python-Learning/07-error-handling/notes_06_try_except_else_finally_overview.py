"""
Demonstrates the full try/except/else/finally structure using a simple number-sum example.

Demonstra a estrutura completa try/except/else/finally usando um exemplo simples de soma de números.
"""

'''
try:
    value1 = int(input('\nEnter the first value: '))
    value2 = int(input('\nEnter the second value: '))
    total = value1 + value2

except Exception as error:
    # print('\nInvalid value, try again')
    print(f'\nInvalid value, error: {error.__class__}')

else:
    print(f'\nThe sum of the values is {total}')

finally:
    print('\nThank you very much for using this program :)')
'''
