"""
Demonstrates the Thermostat class by adjusting its temperature and displaying the formatted result.

Demonstra a classe Thermostat ajustando sua temperatura e exibindo o resultado formatado.
"""

from thermostat import Thermostat
from rich import print, inspect


def main():
    """
    Creates a Thermostat instance, sets its temperature, and prints the formatted value.

    Cria uma instância de Thermostat, define sua temperatura e imprime o valor formatado.
    """
    thermostat = Thermostat()
    thermostat.temperature = 21.3

    inspect(thermostat, private= True, methods= True)
    print(f'Temperature: {thermostat.formatted_temperature}')

if __name__ == "__main__":
    main()

