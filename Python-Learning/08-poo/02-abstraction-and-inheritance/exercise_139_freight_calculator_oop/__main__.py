"""
Demonstrates the Motorcycle, Truck and Drone classes by displaying a freight rate table for a given distance.

Demonstra as classes Motorcycle, Truck e Drone, exibindo uma tabela de tarifas de frete para uma dada distância.
"""

from freight_calculator import *
from rich import print
from rich.table import Table


def main():
    distance = 60
   
    delivery = [Motorcycle(distance), Truck(distance), Drone(distance)]

    table = Table(title = 'Freight Rate Schedule', title_justify = 'center')

    table.add_column('Distance')
    table.add_column('Type')
    table.add_column('Freight')

    for vehicle in delivery:

        freight = vehicle.freight_calculation()

        vehicle_type = type(vehicle).__name__

        table.add_row(f'{distance} km', vehicle_type, f'{freight}')

    print(table)


if __name__ == "__main__":
    main()

    