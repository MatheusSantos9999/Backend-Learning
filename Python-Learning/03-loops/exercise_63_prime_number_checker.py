""" Checks whether a number entered by the user is prime """

from time import sleep

number = int(input('Enter a number: '))

print('Checking if it is prime...')
sleep(0)

prime = True

if number <= 1:
    prime = False

else:
    for i in range (2, int(number ** 0.5) + 1):
        if number % i == 0:
            prime = False
            break

if prime:
    print(f'The number {number} is prime')

else:
    print(f'The number {number} is not prime')


    

