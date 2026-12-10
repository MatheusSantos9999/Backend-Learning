"""
Demonstrates the Diary class by writing entries and reading them back with the correct password.

Demonstra a classe Diary escrevendo anotações e lendo-as de volta com a senha correta.
"""

from diary import Diary
from rich import print


def main():
    """
    Creates a Diary instance, writes entries, and reads them using the password.

    Cria uma instância de Diary, escreve anotações e as lê usando a senha.
    """
    diary = Diary('Apple')
    diary.write('Hello World')
    diary.write('Yoo Chill')

    try:
        diary.read('Apple')

    except Exception as e:
        print(f'[red]ERROR: {e}')

   
if __name__ == "__main__":
    main()

