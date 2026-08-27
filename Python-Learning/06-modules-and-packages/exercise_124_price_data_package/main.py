""" Imports a custom package to display a formatted summary table of a price and its variations """

from price_package.data import data_functions


price = float(input('\nEnter the price: '))
increase_percentage = int(input('\nEnter the increase percentage: '))
decrease_percentage = int(input('\nEnter the decrease percentage: '))

data_functions.data_table(price, increase_percentage, decrease_percentage)

