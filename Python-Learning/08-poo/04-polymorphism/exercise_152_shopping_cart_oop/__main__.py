from shooping_cart import *
from rich import inspect

def main():
    product = Product('PS5', 5000)
    product2 = Product('Xbox Series X', 5000)
    product3 = Product('Nintendo Switch 2', 4000)
    product4 = Product('RTX 5080', 3000)
    product5 = Product('PC Gamer', 20000)

    carrinho = Cart()
    carrinho2 = Cart()

    carrinho = carrinho + product + product2 + product3 + product4
    carrinho2 = carrinho2 + product5
    carrinho2 = carrinho2 + carrinho + product5
    print(carrinho)
    print(carrinho2)


if __name__ == "__main__":
    main()