""" Calculates total spending, counts products over $1000, and finds the cheapest product entered"""

lowest_price = None
cheapest_product = ''
products_over_1000 = 0
total_spent = 0


while True:

    product = input('\nWhat product do you want to buy?: ')
    product_price = float(input('Enter the product price: $ '))

    adjusted_product_price = round(product_price, 2)

    total_spent += adjusted_product_price

    if adjusted_product_price > 1000:

        products_over_1000 += 1

    if lowest_price is None or adjusted_product_price < lowest_price:
        lowest_price= adjusted_product_price
        new_product = product

    keep_going = input('\nDo you want to continue? [S] for yes, [N] for no: ').lower()[0]

    if keep_going == 'n':
        break


print(f'The total spent on products was $ {total_spent}')
print(f'There is a total {products_over_1000} the cost more than $ 1000')
print(f'The cheapest product was {new_product}')


        
        
    

