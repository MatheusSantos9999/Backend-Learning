"""
Demonstrates the Thermostat class by adjusting its temperature and displaying the formatted result.

Demonstra a classe Thermostat ajustando sua temperatura e exibindo o resultado formatado.
"""

from thermostat import Thermostat
from rich import print, inspect


def main():
    thermostat = Thermostat()
    thermostat.temperature = 21.3

    inspect(thermostat, private= True, methods= True)
    print(f'Temperature: {thermostat.formatted_temperature}')

if __name__ == "__main__":
    main()

