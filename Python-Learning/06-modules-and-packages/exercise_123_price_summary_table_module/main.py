""" Imports a custom module to display a formatted summary table of a price and its variations """

import price_data_functions

price = float(input('\nEnter the price: $ '))
increase_percentage = int(input('\nEnter the increase percentage: '))
decreased_percentage = int(input('\nEnter the decrease percentage: '))

price_data_functions.data_table(price, increase_percentage, decreased_percentage)