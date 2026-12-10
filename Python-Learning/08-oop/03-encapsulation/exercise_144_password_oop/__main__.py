"""
Demonstrates the Password class by setting a password, validating it, and displaying its hash.

Demonstra a classe Password definindo uma senha, validando-a e exibindo seu hash.
"""

from password import Password
from rich import inspect


def main():
   """
   Creates a Password instance, stores a hashed password, validates it, and prints the hash.

   Cria uma instância de Password, armazena uma senha em hash, valida-a e imprime o hash.
   """
   credential = Password()
   credential.password = 'Fart'

   inspect(credential, private = True, methods = True)
   print(credential.validate('Fart'))
   print(credential.password)
   
if __name__ == "__main__":
   main()