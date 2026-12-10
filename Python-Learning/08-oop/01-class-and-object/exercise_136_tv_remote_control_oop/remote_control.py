"""
Creates a RemoteControl class that simulates changing channels and volume on a TV using pattern matching.

Cria uma classe RemoteControl que simula a troca de canais e volume de uma TV usando pattern matching.
"""

import rich
from rich.panel import Panel


class RemoteControl:
    """
    Represents a TV remote control, managing power state, channel and volume within fixed limits.

    Representa um controle remoto de TV, gerenciando o estado de energia, canal e volume dentro de limites fixos.
    """

    min_channel:int = 1
    max_channel:int = 6
    min_volume:int = 1
    max_volume:int = 5

    def __init__(self, channel = 1, volume = 2):
        """
        Initializes the remote control with a starting channel, volume, and power state off.

        Inicializa o controle remoto com canal e volume iniciais e estado de energia desligado.
        """
        self.current_channel:int = channel
        self.current_volume:int = volume
        self.is_on:bool = False

    def on_off(self):
        """
        Toggles the TV's power state on or off.

        Alterna o estado de energia da TV entre ligado e desligado.
        """
        self.is_on = not self.is_on

    def forward_channel(self):
        """
        Advances to the next channel, wrapping around to the minimum after the maximum.

        Avança para o próximo canal, voltando ao mínimo após atingir o máximo.
        """
        if self.is_on:
            if self.current_channel == self.__class__.max_channel:
                self.current_channel = self.__class__.min_channel

            else:
                self.current_channel += 1

    def back_channel(self):
        """
        Goes back to the previous channel, wrapping around to the maximum after the minimum.

        Volta para o canal anterior, indo ao máximo após atingir o mínimo.
        """
        if self.is_on:
            if self.current_channel == self.__class__.min_channel:
                self.current_channel = self.__class__.max_channel

            else:
                self.current_channel -= 1

    def up_volume(self):
        """
        Increases the volume by one, up to the maximum allowed.

        Aumenta o volume em um, até o máximo permitido.
        """
        if self.is_on:
            if self.current_volume != self.__class__.max_volume:
                self.current_volume += 1

    def down_volume(self):
        """
        Decreases the volume by one, down to the minimum allowed.

        Diminui o volume em um, até o mínimo permitido.
        """
        if self.is_on:
            if self.current_volume != self.__class__.min_volume:
                self.current_volume -= 1

    def show_tv(self):
        """
        Displays a panel with the current channel and volume, or an "off" message if the TV is off.

        Exibe um painel com o canal e o volume atuais, ou uma mensagem de "desligada" se a TV estiver desligada.
        """
        content = ''
        if not self.is_on:
            content = ':prohibited: [red]The tv is off[/red]'
        else:
            content = 'CHANNEL = '
            for channel in range(self.__class__.min_channel, self.__class__.max_channel + 1):
                content += f'[yellow on yellow] {channel} [/] ' if channel == self.current_channel else f' {channel} '

            content += f'\nVOLUME = '
            for volume in range(self.__class__.min_volume, self.__class__.max_volume + 1):

                content += '[black on cyan] [/]' if volume <= self.current_volume else '[black on white] [/]'

                
                
        tv = Panel(content, title = '[ TV ]', title_align = 'center', width = 40)
        rich.print(tv)
     
        
control = RemoteControl()

while True:
    control.show_tv()
    command_input = input(f' < CH {control.current_channel} > - VOL {control.current_volume} + ')

    match command_input:

        case '0':
            break
        case '@':
            control.on_off()
        case '<':
            control.back_channel()
        case '>':
            control.forward_channel()
        case '-':
            control.down_volume()
        case '+':
            control.up_volume()
    print('\n' * 10)

