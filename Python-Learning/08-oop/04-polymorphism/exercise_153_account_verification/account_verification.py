"""
Defines a Verification hierarchy using regular expressions to polymorphically validate account fields.

Define uma hierarquia de Verification usando expressões regulares para validar polimorficamente campos de conta.
"""

import re
from abc import ABC


class Verification(ABC):
    """
    Abstract base class for polymorphic account field validators.

    Classe base abstrata para validadores polimórficos de campos de conta.
    """

    def __init__(self):
        """
        Initializes the validator with no stored value.

        Inicializa o validador sem nenhum valor armazenado.
        """
        self._value = None

    def validate(self, value):
        """
        Validates the given value according to the subclass rules.

        Valida o valor fornecido de acordo com as regras da subclasse.
        """
        pass


class User(Verification):
    """
    Validates usernames containing 5 to 20 lowercase alphanumeric characters or underscores.

    Valida nomes de usuário contendo de 5 a 20 caracteres alfanuméricos minúsculos ou sublinhados.
    """

    def __init__(self):
        """
        Initializes a username validator.

        Inicializa um validador de nome de usuário.
        """
        super().__init__()

    def validate(self, value):
        """
        Checks whether the username matches the allowed pattern and prints the validation result.

        Verifica se o nome de usuário corresponde ao padrão permitido e imprime o resultado da validação.
        """
        pattern = re.compile(r'[a-z0-9_]{5,20}')
        check_value = pattern.findall(value)

        if check_value:
            self._value = value
            print(f'Value: {self._value} is valid? {bool(check_value)}')
        else:
            print(f'Value: {self._value} is valid? {bool(check_value)}')


class Mail(Verification):
    """
    Validates email addresses against a basic regular expression pattern.

    Valida endereços de e-mail contra um padrão básico de expressão regular.
    """

    def __init__(self):
        """
        Initializes an email validator.

        Inicializa um validador de e-mail.
        """
        super().__init__()

    def validate(self, value):
        """
        Checks whether the email address matches the expected pattern and prints the validation result.

        Verifica se o endereço de e-mail corresponde ao padrão esperado e imprime o resultado da validação.
        """
        pattern = re.compile(r'([a-zA-Z0-9!#$*_]+)@([a-zA-Z]+\.)([a-zA-Z]{2,})')
        check_value = pattern.findall(value)

        if check_value:
            self._value = value
            print(f'Value: {self._value} is valid? {bool(check_value)}')
        else:
            print(f'Value: {self._value} is valid? {bool(check_value)}')


class Password(Verification):
    """
    Validates passwords starting with uppercase letters followed by letters and an optional symbol or digit.

    Valida senhas iniciadas por letras maiúsculas seguidas por letras e um símbolo ou dígito opcional.
    """

    def __init__(self):
        """
        Initializes a password validator.

        Inicializa um validador de senha.
        """
        super().__init__()

    def validate(self, value):
        """
        Checks whether the password matches the required pattern and prints the validation result.

        Verifica se a senha corresponde ao padrão exigido e imprime o resultado da validação.
        """
        pattern = re.compile(r'[A-Z]+[a-zA-Z]{8,}[!#$%*0-9]?')
        check_value = pattern.findall(value)

        if check_value:
            self._value = value
            print(f'Value: {self._value} is valid? {bool(check_value)}')
        else:
            print(f'Value: {self._value} is valid? {bool(check_value)}')


def Verify_Data(obj, value):
    """
    Polymorphically invokes validate() on a validator object, catching any unexpected errors.

    Invoca polimorficamente validate() em um objeto validador, capturando quaisquer erros inesperados.
    """
    try:
        obj.validate(value)
    except Exception:
        print('This cannot be done')
