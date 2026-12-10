"""
Provides functions to display the main menu and a formatted table of registered people.

Fornece funções para exibir o menu principal e uma tabela formatada das pessoas cadastradas.
"""

import json
from ..registration import people_registration


def menu():
    """
    Displays the main menu and starts the registration flow.

    Exibe o menu principal e inicia o fluxo de cadastro.

    Returns:
        None
    """

    screen_text = {
        'main_menu': "MAIN MENU",
        'view_registered_people': "Enter [1] to view registered people",
        'register_person': "Enter [2] to register a new person",
        'exit_program': "Enter [3] to exit the program",
        'json_not_created': "\nThere is no JSON file created to read the data",
        'enter_option': "\nEnter the option: ",
        'enter_name': "\nEnter the name: ",
        'enter_age': "\nEnter the age: ",
        'create_save_json': "\nDo you want to create the json and save the data? press [1] for yes and [2] for no: ",
        'abrupt_termination': "\nThe user tried to close the program unexpectedly",
        'invalid_option': "\nInvalid option!!!",
        'invalid_value': "\nInvalid value",
        'invalid_name': "\nEnter a valid name",
        'invalid_age': "\nEnter a valid age",
        'registration_quantity': "\nHow many people do you want to register?: "}

    people_registration.registration(screen_text)


def data_table(show_json, path):
    """
    Displays a formatted table with the registered people's names and ages, read from a JSON file.

    Exibe uma tabela formatada com os nomes e idades das pessoas cadastradas, lidos de um arquivo JSON.

    Args:
        show_json (bool): Whether to display the table.
        path (str): The path to the JSON file containing the data.

    Returns:
        None
    """
    
    
    if show_json:
        width = 40
        try:
            with open(path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                print(f"\n{'-' * width}")
                print(f'{"NAME".center(20)}{"AGE".center(20)}')
                print('-' * width)

            for name, age in zip(data['people_names'], data['people_ages']):
                
                print(f'{name.center(20)}{(str(age) + " years old").center(20)}')
                

        except FileNotFoundError:
            print('\nNo file found, the json file has not been created yet')

        except KeyError:
            print('\nError! The json file exists, but the data format is incorrect!!!')

