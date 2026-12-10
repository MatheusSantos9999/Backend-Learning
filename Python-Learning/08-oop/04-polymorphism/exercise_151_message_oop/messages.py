"""
Defines styled console message classes demonstrating method overriding with Rich panels.

Define classes de mensagens estilizadas para console demonstrando sobrescrita de métodos com painéis do Rich.
"""

from rich import print
from rich.panel import Panel


class Message:
    """
    Represents a standard notice message displayed inside a styled terminal panel.

    Representa uma mensagem de aviso padrão exibida dentro de um painel estilizado no terminal.
    """

    def __init__(self, message: str):
        """
        Initializes the message text, default notice type, and speech balloon icon.

        Inicializa o texto da mensagem, o tipo padrão de aviso e o ícone de balão de fala.
        """
        self._message = message.strip()
        self._type = 'Notice'
        self._icon = ':speech_balloon:'

    def show(self):
        """
        Renders and prints the message in a black-styled Rich panel.

        Renderiza e imprime a mensagem em um painel do Rich com fundo preto.
        """
        panel = Panel(
            self._message,
            title=f'{self._icon} {self._type} {self._icon}',
            title_align='center',
            style='on black',
        )
        print(panel)


class Warning(Message):
    """
    Represents a warning message displayed inside a yellow-styled terminal panel.

    Representa uma mensagem de alerta exibida dentro de um painel amarelo no terminal.
    """

    def __init__(self, message: str):
        """
        Initializes a warning message with the Warning type label and warning icon.

        Inicializa uma mensagem de alerta com o rótulo Warning e ícone de aviso.
        """
        super().__init__(message)
        self._type = 'Warning'
        self._icon = ':warning:'

    def show(self):
        """
        Renders and prints the warning message in a yellow-styled Rich panel.

        Renderiza e imprime a mensagem de alerta em um painel do Rich com fundo amarelo.
        """
        panel = Panel(
            self._message,
            title=f'{self._icon} {self._type} {self._icon}',
            title_align='center',
            style='on yellow',
        )
        print(panel)


class Error(Message):
    """
    Represents an error message displayed inside a red-styled terminal panel.

    Representa uma mensagem de erro exibida dentro de um painel vermelho no terminal.
    """

    def __init__(self, message: str):
        """
        Initializes an error message with the Error type label and error icon.

        Inicializa uma mensagem de erro com o rótulo Error e ícone de erro.
        """
        super().__init__(message)
        self._type = 'Error'
        self._icon = ':no_entry_sign:'

    def show(self):
        """
        Renders and prints the error message in a red-styled Rich panel.

        Renderiza e imprime a mensagem de erro em um painel do Rich com fundo vermelho.
        """
        panel = Panel(
            self._message,
            title=f'{self._icon} {self._type} {self._icon}',
            title_align='center',
            style='on red',
        )
        print(panel)
