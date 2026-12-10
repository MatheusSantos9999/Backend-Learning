"""
Provides functions to save, check, and retrieve registered people's data, persisting it as JSON.

Fornece funções para salvar, verificar e recuperar dados de pessoas cadastradas, persistindo-os em JSON.
"""

import os
import json
import time
from ..display import data_display

people_data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.json')
print(people_data_path)

registered_data = {
    'people_names': [],
    'people_ages': []
}


def registration_data(names, ages, option):
    """
    Adds the newly entered people to the registered data and optionally saves it to a JSON file.

    Adiciona as pessoas recém-cadastradas aos dados registrados e opcionalmente salva tudo em um arquivo JSON.

    Args:
        names (list): The list of names entered by the user.
        ages (list): The list of ages entered by the user.
        option (bool): Whether to save the data to a JSON file.

    Returns:
        None
    """
    if option:

        if os.path.exists(people_data_path):
            with open(people_data_path, 'r', encoding='utf-8') as file:
                history = json.load(file)

            registered_data['people_names'].extend(history.get('people_names', []))
            registered_data['people_ages'].extend(history.get('people_ages', []))

        registered_data['people_names'].extend(names)
        registered_data['people_ages'].extend(ages)

        with open(people_data_path, 'w', encoding='utf-8') as file:
            json.dump(registered_data, file, indent=4, ensure_ascii=False)

        print('Saving...')

        time.sleep(3)

        print('Successfully saved')

    else:
        registered_data['people_names'].extend(names)
        registered_data['people_ages'].extend(ages)
        print('Warning: if the data is not saved by the end of the program, it will be lost!!!')


def json_exists():
    """
    Checks whether the JSON data file already exists.

    Verifica se o arquivo JSON de dados já existe.

    Returns:
        bool: True if the file exists, False otherwise.
    """
    return os.path.exists(people_data_path)


def display_data(show_json):
    """
    Displays the registered people's data as a formatted table.

    Exibe os dados das pessoas cadastradas em uma tabela formatada.

    Args:
        show_json (bool): Whether to display the table.

    Returns:
        None
    """
    data_display.data_table(show_json, people_data_path)
