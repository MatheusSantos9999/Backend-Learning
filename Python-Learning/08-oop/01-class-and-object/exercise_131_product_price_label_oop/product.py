"""
Creates a Product class that generates a visual price label panel using the rich library.

Cria uma classe Product que gera um painel visual de etiqueta de preço usando a biblioteca rich.
"""

from rich import print
from rich import box
from rich.panel import Panel

class Product:
    """
    Represents a product with a name and price, able to display a formatted price label.

    Representa um produto com nome e preço, capaz de exibir uma etiqueta de preço formatada.
    """

    def __init__(self, name, price):
        """
        Initializes the product with its name and price.

        Inicializa o produto com seu nome e preço.
        """
        self.name = name
        self.price = price

    def label(self):

        """
        Displays a rounded panel containing the product's name and formatted price.

        Exibe um painel arredondado contendo o nome do produto e o preço formatado.
        """
        
        content = f'{self.name.center(30, " ")}'
        content += f'{"-" * 30}'
        formatted_price = f'${self.price:,.2f}'
        content += f'{formatted_price.center(30, ".")}'

        panel = Panel(
            content,
            title = "Product",
            title_align = 'center',
            box = box.ROUNDED,
            width = 34
        )

        print(panel)

product1 = Product('Iphone 17 Pro Max', 1_000)
product2 = Product('PS5', 400)

product1.label()
product2.label()

