"""
Creates a Rectangle class demonstrating encapsulation with validated properties for base, height, area and measures.

Cria uma classe Rectangle demonstrando encapsulamento com propriedades validadas para base, altura, área e medidas. 
"""

class Rectangle:
    """
    Represents a rectangle, validating its base and height, calculating its area, and blocking direct area changes.

    Representa um retângulo, validando sua base e altura, calculando sua área e bloqueando alterações diretas na área. 
    """
    def __init__(self, base = 1, height = 1):
        """
        Initializes the rectangle with validated base and height values.

        Inicializa o retângulo com valores validados de base e altura.
        """
        self._base = None
        self._height = None
        self._area = None

        self.base = base
        self.height = height


    @property
    def base(self):
        """
        Returns the rectangle's base.

        Retorna a base do retângulo.
        """
        return self._base

    @base.setter
    def base(self, value):
        """
        Sets the rectangle's base, validating it is a non-negative number.

        Define a base do retângulo, validando que é um número não negativo.
        """
        if not isinstance(value, float) and not isinstance(value, int):
            raise TypeError('Value must be a number')

        if value < 0:
            raise ValueError('Invalid number')
        else:
            self._base = value


    @property
    def height(self):
        """
        Returns the rectangle's height.

        Retorna a altura do retângulo.
        """
        return self._height


    @height.setter
    def height(self, value):
        """
        Sets the rectangle's height, validating it is a non-negative number.

        Define a altura do retângulo, validando que é um número não negativo.
        """
        if not isinstance(value, float) and not isinstance(value, int):
            raise TypeError('Value must be a number')

        if value < 0:
            raise ValueError('Invalid Value')
        else:
            self._height = value


    @property
    def area(self):
        """
        Calculates and returns the rectangle's area.

        Calcula e retorna a área do retângulo.
        """
        self._area = self._base * self._height
        return self._area

    @area.setter
    def area(self, value):
        """
        Blocks any attempt to set the area directly.

        Bloqueia qualquer tentativa de definir a área diretamente.
        """
        raise PermissionError('Area cannot be configured this way.')


    @property
    def measures(self):
        """
        Returns a formatted string with the base, height and area.

        Retorna uma string formatada com a base, altura e área.
        """
        return f'\n Base = {self.base} \n Height = {self.height} \n Area = {self.area}'

    @measures.setter
    def measures(self, values:tuple):
        """
        Sets both base and height at once from a two-item tuple.

        Define a base e a altura de uma vez a partir de uma tupla com dois itens.
        """
        if not isinstance(values, tuple):
            raise TypeError('The measures must be informed inside a tuple')
        
        if len(values) != 2:
           raise SyntaxError('Inform a tuple with only two numeric values')
        
        if isinstance(values[0], float) or isinstance(values[0], int):
            self.base = values[0]
        else:
            raise TypeError('Base must be a number')
        
        if isinstance(values[1], float) or isinstance(values[1], int):
            self.height = values[1]
        else:
            raise TypeError('Height must be a number')
       
    