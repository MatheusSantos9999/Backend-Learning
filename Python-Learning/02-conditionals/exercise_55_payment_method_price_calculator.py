
""" Calculates the final product price based on the selected payment method """

price = float(input('\nEnter the product price to be paid: $ '))


print('Select a payment method')
print('[D] for cash or check payment (10% discount) ')
print('[C] for full card payment (5% discount)')
print('[2] for two installments on the card')
print('[3] for three installments on the card (20% interest)')


payment = str(input('\n')).strip().upper()


if payment == 'D':
    price = price - (price * 0.10)

    print(f'The total amount paid for the product was: ${price:.2f}')

if payment == 'C':
    price = price - (price * 0.05)

    print(f'The total amount paid for the product was: ${price:.2f}')

elif payment == '2':
    
    print(f'The total amount paid for the product was: ${price:.2f}')

elif payment == '3':
    price = price + (price * 0.20)

    print(f'The total amount paid for the product was: ${price:.2f}')