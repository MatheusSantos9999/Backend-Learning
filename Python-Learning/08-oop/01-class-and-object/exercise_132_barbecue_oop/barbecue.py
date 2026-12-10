"""
Creates a Barbecue class that calculates the meat quantity and cost needed based on the number of guests.

Cria uma classe Barbecue que calcula a quantidade e o custo de carne necessários com base no número de convidados.
"""

import rich
from rich.panel import Panel

class Barbecue:
    """
    Represents a barbecue event, calculating the meat quantity and cost based on shared class rates.

    Representa um evento de churrasco, calculando a quantidade e o custo de carne com base em taxas compartilhadas da classe.
    """

    # Class Attributes
    average_consume:float = 0.400
    price_kg:float = 26.20

    def __init__(self, message, people_number):
        """
        Initializes the barbecue event with a title message and guest count.

        Inicializa o evento de churrasco com uma mensagem de título e o número de convidados.
        """
        self.message = message
        self.people_number = people_number
        
    def __str__(self):
        """
        Returns a readable description of the barbecue event and its guest count.

        Retorna uma descrição legível do evento de churrasco e seu número de convidados.
        """
        return f'This is {self.message} and has {self.people_number} guests participating'

    def calculate_meat_quantity(self) -> float:
        """
        Calculates the total meat quantity needed based on the number of guests.

        Calcula a quantidade total de carne necessária com base no número de convidados.
        """
        return self.people_number * self.__class__.average_consume

    def calculate_meat_total(self) -> float:
        """
        Calculates the total cost of the meat needed.

        Calcula o custo total da carne necessária.
        """
        return self.calculate_meat_quantity() * self.__class__.price_kg

    def calculate_meat_individual_cost(self) -> float:
        """
        Calculates how much each guest should pay individually.

        Calcula quanto cada convidado deve pagar individualmente.
        """
        return self.calculate_meat_total() / self.people_number

    def analyze (self):
        """
        Displays a panel summarizing the barbecue's meat quantity, total cost and individual cost.

        Exibe um painel resumindo a quantidade de carne, o custo total e o custo individual do churrasco.
        """
        
        content = f'\nAnalyzing [green] {self.message}[/] with [blue]{self.people_number} guests invited[/]'
        content += f'\nEvery guest will eat {self.__class__.average_consume} kg of meat and each kg of meat costs $ {self.__class__.price_kg:,.2f}'
        content += f'\n The quantity recommended to buy is {self.calculate_meat_quantity():.3f} of meat'
        content += f'\n The total cost will be $ {self.calculate_meat_total():,.2f}'
        content += f'\n Each person will pay [yellow] ${self.calculate_meat_individual_cost():,.2f} [/] to participate'
        panel = Panel(content, title = 'Barbecue', title_align = 'center', width = 80)

        rich.print(panel)


barbecue = Barbecue('Barbecue with friends', 15)
barbecue.analyze()

              