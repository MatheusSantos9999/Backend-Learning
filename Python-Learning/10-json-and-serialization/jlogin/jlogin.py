"""
CLI login and credential management application backed by a local JSON file.

Aplicação CLI de login e gerenciamento de credenciais persistida em um arquivo JSON local.
"""

import hashlib
import os
from getpass import getpass
from os.path import dirname, join, realpath
from textwrap import dedent

from utils.jlib import JsonManager


class JLogin(JsonManager):
    """
    Manage user registration, authentication, and credential updates via JSON storage.

    Gerencia o cadastro, a autenticação e a atualização de credenciais de usuário via armazenamento JSON.
    """

    def __init__(self):
        """
        Initialize the root directory and credential JSON file path.

        Inicializa o diretório raiz e o caminho do arquivo JSON de credenciais.
        """
        self.root = dirname(realpath(__file__))
        self.path_data = join(self.root, 'data', 'data.json')

    def sign_in(self):
        """
        Register a new user with a salted PBKDF2-SHA256 password hash.

        Cadastra um novo usuário com hash de senha PBKDF2-SHA256 utilizando salt.
        """
        print('### Sign In ###')
        username = input('Enter your username: ')
        password = getpass('Enter your password: ')
        password_verify = getpass('Repeat your password: ')

        while password != password_verify:
            print('Passwords do not match')
            password_verify = getpass('Repeat your password: ')

        salt = os.urandom(16)
        pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
        password_verify = f'{salt.hex()}:{pwd_hash.hex()}'

        JsonManager().create_json(self.path_data, username, password_verify)
        print('Registration done!')

    def home(self, data):
        """
        Display the authenticated user menu and dispatch selected actions.

        Exibe o menu do usuário autenticado e executa as ações selecionadas.
        """
        option = '0'

        while option != '1':
            print(dedent("""
            Menu:

            1 - Update Login
            2 - Exit

            Choose an option:
            """))

            option = input('> ')

            match option:
                case '1':
                    try:
                        self.update_login(data)
                    except KeyboardInterrupt:
                        print('\nCancelled')
                case '2':
                    break
                case _:
                    print('Invalid option, try again')

    def update_login(self, data):
        """
        Verify the current password and update the stored username and password hash.

        Verifica a senha atual e atualiza o nome de usuário e o hash de senha armazenados.
        """
        print('=== Update Login ===')

        new_username = input('Enter your new username: ')
        old_password = getpass('Enter your old password: ')

        salt_hex, hash_hex = data['password'].split(':')
        salt = bytes.fromhex(salt_hex)
        test_hash = hashlib.pbkdf2_hmac('sha256', old_password.encode('utf-8'), salt, 100000)

        while test_hash.hex() != hash_hex:
            print('Passwords do not match')
            old_password = getpass('Enter your old password: ')
            test_hash = hashlib.pbkdf2_hmac('sha256', old_password.encode('utf-8'), salt, 100000)

        new_password = getpass('Enter your new password: ')
        new_repeat_password = getpass('Repeat your new password: ')

        while new_password != new_repeat_password:
            print('New passwords do not match.')
            new_repeat_password = getpass('Repeat your new password: ')

        salt = os.urandom(16)
        pwd_hash = hashlib.pbkdf2_hmac('sha256', new_repeat_password.encode('utf-8'), salt, 100000)
        new_password_verify = f'{salt.hex()}:{pwd_hash.hex()}'

        data['username'] = new_username
        data['password'] = new_password_verify

        JsonManager().update_json(self.path_data, data)

    def logging_in(self, data):
        """
        Authenticate an existing user against the stored username and salted password hash.

        Autentica um usuário existente comparando o nome de usuário e o hash de senha armazenados.
        """
        print('### Sign In ###')
        username = input('Enter your username: ')
        while username != data['username']:
            print('Username invalid')
            username = input('Enter your username: ')

        password = getpass('Enter your password: ')
        salt_hex, hash_hex = data['password'].split(':')
        salt = bytes.fromhex(salt_hex)
        test_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

        while test_hash.hex() != hash_hex:
            print('Passwords do not match')
            password = getpass('Enter your password: ')
            test_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

        print('Login successful! Welcome back.')
        self.home(data)

    def main(self):
        """
        Run the login flow if credential data exists, or start user registration otherwise.

        Executa o fluxo de login se os dados de credenciais existirem, ou inicia o cadastro caso contrário.
        """
        data = JsonManager().read_json(self.path_data)
        if data:
            try:
                self.logging_in(data)
            except KeyboardInterrupt:
                print('\nCancelled')
        else:
            try:
                self.sign_in()
            except KeyboardInterrupt:
                print('\nCancelled')


if __name__ == '__main__':
    jl = JLogin()
    jl.main()
