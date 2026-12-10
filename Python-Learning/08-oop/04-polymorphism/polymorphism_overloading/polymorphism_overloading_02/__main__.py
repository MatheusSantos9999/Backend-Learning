"""
Entry point demonstrating operator overloading on Wallet instances using +=, -=, ==, <, and >.

Ponto de entrada que demonstra sobrecarga de operadores em instâncias de Wallet usando +=, -=, ==, < e >.
"""

from polymorphism_overloading_02 import *


def main():
    """
    Modifies a wallet balance with in-place operators, compares two wallets, and prints the first wallet.

    Modifica o saldo de uma carteira com operadores in-place, compara duas carteiras e imprime a primeira carteira.
    """
    wallet1 = Wallet(100)
    wallet2 = Wallet(1050)

    wallet1 += 1000
    wallet1 -= 50

    if wallet1 == wallet2:
        print('You have the same wallet balance')
    else:
        print('The wallet balance is different')

    if wallet1 < wallet2:
        print('The second wallet has more money than the first')
    elif wallet1 > wallet2:
        print('The first wallet has more money than the second')
    else:
        pass

    print(wallet1)


if __name__ == "__main__":
    main()
