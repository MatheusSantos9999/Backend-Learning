"""
Entry point demonstrating polymorphic validation of email, password, and username inputs.

Ponto de entrada que demonstra a validação polimórfica de entradas de e-mail, senha e nome de usuário.
"""

from account_verification import *


def main():
    """
    Runs validation checks for sample email, password, and username values.

    Executa verificações de validação para valores de exemplo de e-mail, senha e nome de usuário.
    """
    Verify_Data(Mail(), 'xpto@outlook.com')
    Verify_Data(Password(), 'KaioCesar')
    Verify_Data(User(), 'ka1234')


if __name__ == '__main__':
    main()
