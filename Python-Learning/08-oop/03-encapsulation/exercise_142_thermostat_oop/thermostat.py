"""
Creates a Thermostat class demonstrating encapsulation with a private attribute and a validated property.

Cria uma classe Thermostat demonstrando encapsulamento com um atributo privado e uma propriedade validada. 
"""

class Thermostat:
    """
    Represents a thermostat with a private temperature, keeping it within a valid range and rounded to the nearest 0.5.

    Representa um termostato com uma temperatura privada, mantendo-a dentro de um intervalo válido e arredondada para o 0.5 mais próximo. 
    """

    def __init__(self):
        """
        Initializes the thermostat with a default private temperature of 24 degrees.

        Inicializa o termostato com uma temperatura privada padrão de 24 graus.
        """
        self.__temperature = 24

    @property
    def temperature(self):
        """
        Returns the current temperature as a string.

        Retorna a temperatura atual como uma string.
        """
        return f'{self.__temperature}'

    @temperature.setter
    def temperature(self, adjustment):
        """
        Sets the temperature, rounding it to the nearest 0.5 and clamping it between 16 and 30.

        Define a temperatura, arredondando-a para o 0.5 mais próximo e limitando-a entre 16 e 30.
        """

        if adjustment % 0.5 != 0:
           adjustment =  round(adjustment * 2) / 2


        if adjustment < 16:
            self.__temperature = 16

        elif adjustment > 30:
            self.__temperature = 30

        else:
            self.__temperature = adjustment

    @property
    def formatted_temperature(self):
        """
        Returns the current temperature formatted with the degrees Celsius symbol.

        Retorna a temperatura atual formatada com o símbolo de graus Celsius.
        """
        return f'{self.__temperature} {chr(176)}C'

    