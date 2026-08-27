""" Calculates the ticket price based on the travel distance """

travel_distance = int(input(' \n Enter the travel distance in km: '))


if travel_distance <= 200:
    travel_price = travel_distance * 0.50
    print(f'The total amount to be paid for the ticket is $ {travel_price:.2f}')


else:
    travel_price = travel_distance * 0.45
    print(f'The total amount to be paid for the ticket is $ {travel_price:.2f}')
