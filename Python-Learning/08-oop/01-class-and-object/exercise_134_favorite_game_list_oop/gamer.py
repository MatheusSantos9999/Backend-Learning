"""
Creates a Gamer class that stores and displays a player's favorite games in alphabetical order.

Cria uma classe Gamer que armazena e exibe os jogos favoritos de um jogador em ordem alfabética.
"""


from rich.panel import Panel
from rich.table import Table
from rich import print


class Gamer:
    """
    Represents a gamer with a name, nickname and a sorted list of favorite games.

    Representa um jogador com nome, apelido e uma lista ordenada de jogos favoritos.
    """
    
    def __init__(self, name, nickname):
        """
        Initializes the gamer with name, nickname, and an empty list of favorite games.

        Inicializa o jogador com nome, apelido e uma lista vazia de jogos favoritos.
        """
        self.name = name
        self.nickname = nickname
        self.games = []


    def favorite_games(self, game):
        """
        Adds a new game to the favorites list, keeping it sorted alphabetically.

        Adiciona um novo jogo à lista de favoritos, mantendo-a ordenada alfabeticamente.
        """

        self.games.append(game)
        self.games = sorted(self.games, key = str.lower)
        

    def record_gamer(self):
        """
        Displays a panel with the gamer's name, nickname and favorite games.

        Exibe um painel com o nome, apelido e jogos favoritos do jogador.
        """
                 
        table = Table(title = f'\nReal name: [black on white][blue]{self.name}[/][/]', box = None)

        table.add_column('\n[yellow]Favorite Games: [/]')

        for game in self.games:
            table.add_row(f':video_game: [blue]{game}[/]')

        panel = Panel(table ,title = f'Player: <{self.nickname}>', title_align = 'center', style = 'red', width = 50)
        print(panel)
                
            


player1 = Gamer('Mary', 'FuryMary')
player1.favorite_games('Minecraft')
player1.favorite_games('God of War')
player1.favorite_games('Spider-Man')
player1.record_gamer()

player2 = Gamer('Jessie', 'Xxx_Jessie')
player2.favorite_games('Call of Duty')
player2.favorite_games('Battlefield')
player2.record_gamer()

