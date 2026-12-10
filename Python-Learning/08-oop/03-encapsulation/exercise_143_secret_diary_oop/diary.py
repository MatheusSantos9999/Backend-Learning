"""
Creates a Diary class demonstrating encapsulation with a private password protecting the diary's secrets.

Cria uma classe Diary demonstrando encapsulamento com uma senha privada protegendo os segredos do diário.
"""

from rich import print


class Diary:
    """
    Represents a secret diary, requiring the correct password to read its entries or change it.

    Representa um diário secreto, exigindo a senha correta para ler suas anotações ou alterá-la.
    """

    def __init__(self, diary_password):
        """
        Initializes the diary with an empty list of secrets and a stripped private password.

        Inicializa o diário com uma lista vazia de segredos e uma senha privada sem espaços nas pontas.
        """
        self.__secrets = []
        self.__password = diary_password.strip()


    def write(self, message):
        """
        Adds a new entry to the diary if the message is a non-empty string.

        Adiciona uma nova anotação ao diário se a mensagem for uma string não vazia.
        """
        if isinstance(message, str) and len(message) > 0:
            self.__secrets.append(message.strip())

    
    def read(self, diary_password = None):
        """
        Displays all diary entries if the given password matches, otherwise raises a PermissionError.

        Exibe todas as anotações do diário se a senha informada corresponder, senão levanta um PermissionError.
        """
        if diary_password != self.__password:
            raise PermissionError('Invalid password! You cannot read my diary')
        else:
            print(f'[green]Access Granted![/]')
            for secret in self.__secrets:
                print(f'- {secret}')

    
    @property
    def password(self):
        """
        Blocks any attempt to read the password directly.

        Bloqueia qualquer tentativa de ler a senha diretamente.
        """
    
        raise PermissionError("Nobody has permission to see the password")


    @password.setter
    def password(self, new_password):
        """
        Changes the password after confirming the current one entered by the user.

        Altera a senha após confirmar a senha atual digitada pelo usuário.
        """
        current_password = input('Inform the password: ')

        if current_password != self.__password:
            raise PermissionError('Invalid Password, the permission to change the password is not granted')
        
        else:
            self.__password = new_password

