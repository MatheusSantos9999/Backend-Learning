"""
Entry point demonstrating operator overloading by combining products and shopping carts.

Ponto de entrada que demonstra sobrecarga de operadores combinando produtos e carrinhos de compras.
"""

from shopping_cart import *


def main():
    """
    Creates sample products, combines them into two shopping carts using +, and prints both receipts.

    Cria produtos de exemplo, combina-os em dois carrinhos de compras usando + e imprime ambos os recibos.
    """
    product = Product('PS5', 5000)
    product2 = Product('Xbox Series X', 5000)
    product3 = Product('Nintendo Switch 2', 4000)
    product4 = Product('RTX 5080', 3000)
    product5 = Product('Gaming PC', 20000)

    cart = Cart()
    cart2 = Cart()

    cart = cart + product + product2 + product3 + product4
    cart2 = cart2 + product5
    cart2 = cart2 + cart + product5
    print(cart)
    print(cart2)


if __name__ == "__main__":
    main()
