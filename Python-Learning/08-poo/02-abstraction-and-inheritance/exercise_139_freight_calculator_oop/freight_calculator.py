"""
Creates an abstract Transport class and three vehicle types (Motorcycle, Truck, Drone) that calculate freight based on distance.

Cria uma classe abstrata Transport e três tipos de veículo (Motorcycle, Truck, Drone) que calculam o frete com base na distância.
"""

from abc import ABC, abstractmethod

class Transport(ABC):
    """
    Represents an abstract transport vehicle, requiring subclasses to implement freight calculation.

    Representa um veículo de transporte abstrato, exigindo que as subclasses implementem o cálculo do frete.
    """
    def __init__(self, distance = 0):
        self.distance = distance
        self.freight = 0

    @abstractmethod
    def freight_calculation(self):
        """
        Calculates the freight cost. Must be implemented by subclasses.

        Calcula o custo do frete. Deve ser implementado pelas subclasses.
        """
        pass


class Motorcycle(Transport):
    """
    Represents a motorcycle delivery, with a fixed rate per kilometer.

    Representa uma entrega de motocicleta, com uma taxa fixa por quilômetro.
    """
    factor:float = 0.5

    def __init__(self, distance = 0):
        super().__init__(distance)

    def freight_calculation(self):
        self.freight = self.distance * Motorcycle.factor
        return f'$ {self.freight:,.2f}'


class Truck(Transport):
    """
    Represents a truck delivery, only available for distances of 50 km or more.

    Representa uma entrega de caminhão, disponível apenas para distâncias de 50 km ou mais.
    """
    factor:float = 1.20

    def __init__(self, distance=0):
        super().__init__(distance)

    def freight_calculation(self):
        if self.distance >= 50:
            self.freight = self.distance * Truck.factor
            return f'$ {self.freight:,.2f}'
        else:
            return 'The minimum delivery distance for trucks is 50 km'


class Drone(Transport):
    """
    Represents a drone delivery, only available for distances of up to 10 km.

    Representa uma entrega de drone, disponível apenas para distâncias de até 10 km.
    """
    factor:float = 9.50

    def __init__(self, distance=0):
        super().__init__(distance)

    def freight_calculation(self):
        if self.distance <= 10:
            self.freight = self.distance * Drone.factor
            return f'$ {self.freight:,.2f}'
        else:
            return 'The maximum drone delivery range is 10 km'

        