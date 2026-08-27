""" Calculates the price to pay for a car rental based on days rented and km driven """

days_rented = int(input('Enter the number of days the car was rented: '))

km_driven = int(input('Enter how many km the car was driven: '))

print(f'The price to pay is $ {(days_rented * 60) + (km_driven * 0.15):.2f}')
