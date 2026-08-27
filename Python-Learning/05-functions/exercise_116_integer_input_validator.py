""" Validates that the user enters a valid integer, retrying until they succeed"""

import os
number = 0
clear = ''

def clear_screen():
    """
    Clears the terminal screen.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def read_int(n):
    """
    Validates and reads an integer entered by the user, retrying until a valid one is entered.

    Args:
        n (str): The initial input value (unused, overwritten inside the function).

    Returns:
        int: The valid integer entered by the user.
    """
    while True:
        n = input('\nEnter an integer: ')
        try:

            numbers = int(n)
            print(f'Congratulations, you entered the number {numbers}!!!')
            return(numbers)
            
   
        except ValueError :
            print("Error, this is not an integer, try again")

        
number_result = read_int(number)

while clear != 'p':
    clear = input('\nEnter [p] to clear the screen: ').lower().strip()

    if clear == 'p':
        clear_screen()
        break


        


