"""
Defines Cart and Product classes demonstrating operator overloading (__add__) for combining products and carts.

Define as classes Cart e Product demonstrando sobrecarga de operador (__add__) para combinar produtos e carrinhos.
"""

from babel.numbers import format_currency


class Cart:
    """
    Represents a shopping cart that supports adding products or other carts via the + operator.

    Representa um carrinho de compras que permite adicionar produtos ou outros carrinhos pelo operador +.
    """

    def __init__(self):
        """
        Initializes an empty shopping cart with a total cost of zero.

        Inicializa um carrinho de compras vazio com custo total igual a zero.
        """
        self.products = []
        self.__total = 0

    def __add__(self, other):
        """
        Adds a Product or another Cart to this cart and returns the updated cart.

        Adiciona um Product ou outro Cart a este carrinho e retorna o carrinho atualizado.
        """
        if isinstance(other, Product | Cart):
            self.products.append(other)
            return self
        else:
            raise ValueError('Invalid Product')

    def __str__(self):
        """
        Calculates the cart total and returns a formatted receipt listing all products and total cost.

        Calcula o total do carrinho e retorna um recibo formatado listando todos os produtos e o custo total.
        """
        self.__total = 0
        content = ''
        content += f'{50 * "-"}'
        for obj in self.products:
            if isinstance(obj, Product):
                content += f"\n{obj.name} ({format_currency(obj.price, 'BRL', locale='pt_BR')})"
                self.__total += obj.price

            elif isinstance(obj, Cart):
                for product in obj.products:
                    content += f"\n{product.name} ({format_currency(product.price, 'BRL', locale='pt_BR')})"
                    self.__total += product.price
        content += f'\n{50 * "-"}'
        content += f"\nThe total cost is ({format_currency(self.__total, 'BRL', locale='pt_BR')})"
        return content

    @property
    def total(self):
        """
        Returns the calculated total price of the cart.

        Retorna o preço total calculado do carrinho.
        """
        return self.__total

    @total.setter
    def total(self, prices):
        """
        Prevents direct modification of the cart total by raising PermissionError.

        Impede a modificação direta do total do carrinho lançando PermissionError.
        """
        raise PermissionError("It's not possible to alter the price this way")


class Product:
    """
    Represents a store product with a name and price.

    Representa um produto de loja com nome e preço.
    """

    def __init__(self, name: str = None, price: int = 0):
        """
        Initializes a product with the given name and price.

        Inicializa um produto com o nome e o preço fornecidos.
        """
        self.name = name
        self.price = price
