"""
Provides the main registration menu loop, allowing the user to view, register, and exit.

Fornece o loop principal do menu de cadastro, permitindo ao usuário visualizar, cadastrar e sair.
"""

import os
import sys
from ..data import people_data


def clear_screen():
    """
    Clears the terminal screen.

    Limpa a tela do terminal.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def registration(screen_text):
    """
    Runs the main registration menu loop, allowing the user to view, register, or exit.

    Executa o loop principal do menu de cadastro, permitindo ao usuário visualizar, cadastrar ou sair.

    Args:
        screen_text (dict): Dictionary containing all the text strings displayed to the user.

    Returns:
        None
    """
    names = []
    ages = []

    while True:

        print(f'{"-" * 40}',
          f'{screen_text["main_menu"].center(40)}',
          f'{"-" * 40}',
          f'{screen_text["view_registered_people"]}',
          f'{screen_text["register_person"]}',
          f'{screen_text["exit_program"]}', 
          f'{"-" * 40}', sep='\n')

        try:

            choice = int(input(screen_text['enter_option']))

            if choice == 1:

                if people_data.json_exists():
                    show_json = True
                    people_data.display_data(show_json)
                        
                else:
                    print(screen_text['json_not_created'])
                
                    

                    
            if choice == 2:
                
                while True:
                    try:
                        number_of_people = int(input(screen_text['registration_quantity']))
                        break

                    except KeyboardInterrupt:
                        print(screen_text['abrupt_termination'])
                
                    except ValueError:
                        print(screen_text['invalid_value'])


                for _ in range(0, number_of_people):
                
                    while True:
                        try:
                            name = str(input(screen_text['enter_name']))

                            if name.isalpha():
                                names.append(name)
                                break
            
                            print(screen_text['invalid_name'])

                        except KeyboardInterrupt:
                            print(screen_text['abrupt_termination'])
                        
                        except ValueError:
                             print(screen_text['invalid_name'])

                    while True:
                        try:
                            age = int(input(screen_text['enter_age']))

                            if age >= 0 and age <= 120:
                                ages.append(age)
                                break
            
                            print(screen_text['invalid_age'])

                        except KeyboardInterrupt:
                            print(screen_text['abrupt_termination'])
            
                        except ValueError:
                            print(screen_text['invalid_age'])
            
                while True:
                    try:
                        save_option = int(input(screen_text['create_save_json']))

                        if save_option == 1:
                                save = True
                                break

                        if save_option == 2:
                                save = False
                                break
            
                        print(screen_text['invalid_option'])

                    except KeyboardInterrupt:
                        print(screen_text['abrupt_termination'])
            
                    except ValueError:
                        print(screen_text['invalid_option'])
        
                people_data.registration_data(names, ages, save)

                names.clear()
                ages.clear()




            if choice == 3:
                break

        except KeyboardInterrupt:
            print(screen_text['abrupt_termination'])
            
        except ValueError:
            print(screen_text['invalid_option'])

    
    if choice == 3:
        clear_screen()
        sys.exit()