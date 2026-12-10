"""
Entry point demonstrating polymorphic opening of DOC and PDF archives.

Ponto de entrada que demonstra a abertura polimórfica de arquivos DOC e PDF.
"""

from extensions import *


def main():
    """
    Creates DOC and PDF archives, opens each polymorphically, and displays their full names.

    Cria arquivos DOC e PDF, abre cada um polimorficamente e exibe seus nomes completos.
    """
    archive1 = DOC('Numbered Proof', 250000)
    archive2 = PDF('Contract', 1000000)

    open_archive(archive1)
    print(archive1.full_name)

    open_archive(archive2)
    print(archive2.full_name)


if __name__ == "__main__":
    main()
