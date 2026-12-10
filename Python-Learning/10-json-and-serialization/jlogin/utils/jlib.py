"""
Helper utilities for creating, reading, and updating JSON credential files.

Utilitários auxiliares para criar, ler e atualizar arquivos JSON de credenciais.
"""

from json import dump, load
from os.path import isfile
from pathlib import Path


class JsonManager:
    """
    Provide basic file-based JSON persistence operations for user credentials.

    Fornece operações básicas de persistência em arquivo JSON para credenciais de usuário.
    """

    def create_json(self, filepath, *args):
        """
        Create a JSON file storing the given username and password hash.

        Cria um arquivo JSON armazenando o nome de usuário e o hash de senha informados.
        """
        data = {"username": f"{args[0]}", "password": f"{args[1]}"}
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)

        with open(filepath, 'w', encoding='utf-8') as f:
            dump(data, f, indent=2, separators=(',', ': '))

    def read_json(self, filepath):
        """
        Read and return JSON data from filepath, or return False if the file does not exist.

        Lê e retorna os dados JSON de filepath, ou retorna False se o arquivo não existir.
        """
        if isfile(filepath):
            with open(filepath, encoding='utf-8') as f:
                data = load(f)
            return data
        return False

    def update_json(self, filepath, data):
        """
        Overwrite filepath with the updated credential dictionary in JSON format.

        Sobrescreve filepath com o dicionário de credenciais atualizado em formato JSON.
        """
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)

        with open(filepath, 'w', encoding='utf-8') as f:
            dump(data, f, indent=2, separators=(',', ': '))
