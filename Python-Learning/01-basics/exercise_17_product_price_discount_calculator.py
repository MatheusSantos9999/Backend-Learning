""" Calculates the product price with a 5% discount applied """

price = float(input('Enter the product price $: '))

discount = price * 0.05

print(f'The product price with a 5% discount is $ {(price - discount):.2f}')
