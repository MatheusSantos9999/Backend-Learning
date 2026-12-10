"""
Provides functions to read and validate user input for prices, percentages, and display options, handling errors.

Fornece funções para ler e validar entradas do usuário para preços, porcentagens e opções de exibição, tratando erros.
"""

import os
import sys
from ..calculations import price_calculator


def clear_screen():
    """
    Clears the terminal screen.

    Limpa a tela do terminal.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def read_money(price_prompt, increase_prompt, decrease_prompt, condition_prompt):
    """
    Reads and validates the price, percentages, and display option entered by the user, handling errors.

    Lê e valida o preço, as porcentagens e a opção de exibição informados pelo usuário, tratando erros.

    Args:
        price_prompt (str): Text displayed when asking the user for the price.
        increase_prompt (str): Text displayed when asking the user for the increase percentage.
        decrease_prompt (str): Text displayed when asking the user for the decrease percentage.
        condition_prompt (str): Text displayed when asking the user whether numbers should use a comma or a period.

    Returns:
        None
    """
    
    while True:

        condition = False
    
        while True:
            try:
                price_input = float(input(price_prompt))
                break

            except KeyboardInterrupt:
                print('\nThe user tried to close the program abruptly')
            
            except ValueError:
                print('\nInvalid price, enter a valid price value')


        while True:
            try:
                increase_input = float(input(increase_prompt))
                break

            except KeyboardInterrupt:
                print('\nThe user tried to close the program abruptly')
            
            except ValueError:
                print('\nInvalid percentage, enter a valid increase percentage')


        while True:
            try:
                decrease_input = float(input(decrease_prompt))
                break

            except KeyboardInterrupt:
                print('\nThe user tried to close the program abruptly')
            
            except ValueError:
                print('\nInvalid percentage, enter a valid decrease percentage')

        
        while True:
            try:
                condition_input = int(input(condition_prompt))
                
                if condition_input == 1:
                    condition = True
                    break

                if condition_input == 2:
                    break

                print('\nInvalid option!!!')

            except KeyboardInterrupt:
                print('\nThe user tried to close the program abruptly')
            
            except ValueError:
                print('\nInvalid option!!!')


        price_calculator.data_info(price_input, increase_input, decrease_input, condition)


        while True:
            try:
                print('\nOptions: ',
                      'press [1] to end the program and clear the screen',
                      'press [2] to clear the screen, but keep the program running',
                      'press [3] to keep the program running without clearing the screen', sep='\n')
                keep_going = int(input('\nEnter the option:  '))
                
                if keep_going == 1:
                    break

                if keep_going == 2:
                    clear_screen()
                    break

                if keep_going == 3:
                    break

                print('\nInvalid option!!!')

            except KeyboardInterrupt:
                print('\nThe user tried to close the program abruptly')
            
            except ValueError:
                print('\nInvalid option!!!')
        
        if keep_going == 1:
            clear_screen()
            sys.exit()