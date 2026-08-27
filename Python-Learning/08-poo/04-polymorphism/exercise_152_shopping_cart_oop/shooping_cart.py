from babel.numbers import format_currency

class Cart:
    def __init__(self):
        self.products = []
        self.total = 0

    def __add__(self, other):
        if isinstance(other, Product|Cart):
           self.products.append(other)
           return self
        else:
            raise ValueError('Invalid Product')

    def __str__(self):

        content = ''
        content += f'{50 * "-"}'
        for obj in self.products:
            if isinstance(obj, Product):
                content += f"\n{obj.name} ({format_currency(obj.price, 'BRL', locale='pt_BR')})"
                self.total += obj.price

            elif isinstance(obj, Cart):
                for products in obj.products:
                    content += f"\n{products.name} ({format_currency(products.price, 'BRL', locale='pt_BR')})"
                    self.total += products.price
        content += f'\n{50 * "-"}'
        content += f"\nThe total cost has ({format_currency(self.total, 'BRL', locale='pt_BR')})"
        return content

    
    @property
    def total(self):
        return self.total

    def total(self,prices):
        raise PermissionError('Its not possible to altere price this way')

        

class Product:
    def __init__(self, name:str = None, price:int = 0 ):
        self.name = name
        self.price = price