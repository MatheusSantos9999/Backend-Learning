""" Registers products with their price in a tuple and displays them as a formatted table """

registration_tuple = ()


while True:

    product_name = input('\nEnter the product name: ')

    product_price = float(input('\nEnter the product price: $ '))

    registration_tuple = registration_tuple + ((product_name, product_price),)

    keep_going = input('\nDo you want to continue? [s] for yes, [n] for no: ').lower().strip()

    if keep_going == 'n':
        break


print('\nProduct table: ')
print('-------------------------------')
print(f'{"Product":<15} | {"Price":<7}')
print('-------------------------------')


for product, price in registration_tuple:
    print(f'{product:<15} | $ {price:>6.2f}')
