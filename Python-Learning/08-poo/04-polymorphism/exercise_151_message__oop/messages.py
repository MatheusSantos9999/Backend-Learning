from rich import print
from rich.panel import Panel

class Message:
    def __init__(self, message:str):
        self._message = message.strip()
        self._type = 'Notice'
        self._icon = ':speech_balloon:'

    def show(self):
       panel = Panel(self._message, title = f'{self._icon} {self._type} {self._icon}', title_align = 'center', style = 'on black')
       print(panel)


class Warning(Message):
    def __init__(self, message:str):
        super().__init__(message)
        self._type = 'Warning'
        self._icon = ':warning:'

    def show(self):
        panel = Panel(self._message, title = f'{self._icon} {self._type} {self._icon}', title_align = 'center', style = 'on yellow')
        print(panel)


class Error(Message):
    def __init__(self, message:str):
        super().__init__(message)
        self._type = 'Error'
        self._icon = ':no_entry_sign:'

    def show(self):
        panel = Panel(self._message, title = f'{self._icon} {self._type} {self._icon}', title_align = 'center', style = 'on red')
        print(panel)
