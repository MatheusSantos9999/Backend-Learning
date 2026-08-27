"""
Demonstrates the Password class by setting a password, validating it, and displaying its hash.

Demonstra a classe Password definindo uma senha, validando-a e exibindo seu hash.
"""

from password import Password
from rich import inspect


def main():

   credential = Password()
   credential.password = 'Fart'

   inspect(credential, private = True, methods = True)
   print(credential.validate('Fart'))
   print(credential.password)
   
if __name__ == "__main__":
   main()