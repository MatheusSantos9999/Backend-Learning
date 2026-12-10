"""
Creates a Password class demonstrating encapsulation by storing only a hashed password, never the plain text.

Cria uma classe Password demonstrando encapsulamento ao armazenar apenas a senha em hash, nunca o texto puro.
"""

import hashlib


class Password:
    """
    Represents a hashed password, validating attempts without ever exposing the original text.

    Representa uma senha em hash, validando tentativas sem nunca expor o texto original.
    """
    def __init__(self):
        """
        Initializes the password manager with an empty private hash.

        Inicializa o gerenciador de senha com um hash privado vazio.
        """
        self.__hash = None


    @property
    def password(self):
        """
        Returns the stored password hash.

        Retorna o hash da senha armazenada.
        """
        return self.__hash

    @password.setter
    def password(self, keyword):
        """
        Hashes and stores a new password, raising an error if the given keyword is empty.

        Gera o hash e armazena uma nova senha, levantando um erro se a palavra-chave informada estiver vazia.
        """
        if len(keyword) > 0:
            self.__hash = hashlib.sha256(keyword.encode('utf-8')).hexdigest()
            
        else:
            raise ValueError('Invalid Password')


    def validate(self, correct_password):
        """
        Checks whether the given password matches the stored hash, raising an error if it doesn't.

        Verifica se a senha informada corresponde ao hash armazenado, levantando um erro se não corresponder. 
        """
        correct_password = hashlib.sha256(correct_password.encode('utf-8')).hexdigest()

        if correct_password != self.__hash:
            raise PermissionError(f'\nIncorrect Password')
        
        else:
            print(f'\nCorrect Password')
            return True
        