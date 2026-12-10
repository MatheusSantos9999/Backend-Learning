"""
Creates a Pen class that writes colored text to the terminal, only when the pen is open.

Cria uma classe Pen que escreve texto colorido no terminal, apenas quando a caneta está aberta.
"""

from rich.color import Color

class Pen:
    """
    Represents a colored pen that can be opened, closed, and used to write colored text.

    Representa uma caneta colorida que pode ser aberta, fechada e usada para escrever texto colorido. 
    """
    
    def __init__(self, color):
        """
        Initializes the pen with a color, closed by default.

        Inicializa a caneta com uma cor, fechada por padrão.
        """
        self.color = color
        self.is_open = False
        self.line_breaker = 0
          
    def open(self):
        """
        Opens the pen, allowing it to write.

        Abre a caneta, permitindo que ela escreva.
        """
        self.is_open = True

    def close(self):
        """
        Closes the pen, preventing it from writing.

        Fecha a caneta, impedindo que ela escreva.
        """
        self.is_open = False
           
    def write(self, message):
        """
        Writes a message in the pen's color, if the pen is open.

        Escreve uma mensagem na cor da caneta, se a caneta estiver aberta.
        """
  
        color = Color.parse(self.color)
        rgb = color.get_truecolor()
        ansi = f'\033[38;2;{rgb.red};{rgb.green};{rgb.blue}m'
        reset = '\033[0m'
        

        if self.is_open:

            text = (f' {ansi} {message}\033[0m')
        
            print(text, end = " ")

        else:
            print(f'The {ansi} pen {reset} is not open')

    def line_break(self, quantity):
        """
        Prints a given number of blank lines.

        Imprime uma quantidade determinada de linhas em branco.
        """
        self.line_breaker = quantity

        for _ in range(0, quantity):
            print()



blue_pen = Pen('Blue')
red_pen = Pen('Red')
green_pen = Pen('Green')

blue_pen.open()
red_pen.open()
green_pen.open()
blue_pen.close()

blue_pen.write('Earth is blue')
blue_pen.line_break(2)
red_pen.write('Mars is red')
green_pen.write('The book is on the table')

