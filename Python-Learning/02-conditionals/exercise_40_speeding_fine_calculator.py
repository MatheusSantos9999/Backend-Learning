""" Calculates a speeding fine if the car's speed exceeds 80 km/h """

car_speed = int(input('\n Enter the speed the user was driving the car at: '))


if car_speed > 80:
    
    fine_amount = 7 * (car_speed - 80)

    print(f'The user was driving at {car_speed} km/h and received a $ {fine_amount} fine')


else:
    print('The user was within the speed limit')