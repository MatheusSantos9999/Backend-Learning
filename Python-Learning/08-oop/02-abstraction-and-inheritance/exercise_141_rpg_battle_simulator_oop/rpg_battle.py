"""
Creates an abstract Character class with two subclasses (Warrior and Wizard) that can attack and heal in a simulated RPG battle.

Cria uma classe abstrata Character com duas subclasses (Warrior e Wizard) que podem atacar e curar em uma batalha de RPG simulada.
"""

from abc import ABC, abstractmethod
import random
import rich
from rich.panel import Panel

class Character(ABC):
    """
    Represents an abstract RPG character, requiring subclasses to implement healing.

    Representa um personagem de RPG abstrato, exigindo que as subclasses implementem a cura.
    """
    def __init__(self, name = '', life = 0):
        """
        Initializes the RPG character with a name, life points, strength, and attack list.

        Inicializa o personagem de RPG com nome, pontos de vida, força e lista de ataques.
        """
        self.name = name
        self.life = life
        self.strength = 0
        self.attacks = []

    def attack(self, target = '', strength = 0):
        """
        Attacks a target character with a random attack, dealing damage if both are alive.

        Ataca um personagem alvo com um ataque aleatório, causando dano se ambos estiverem vivos.
        """

        blow = self.attacks[random.randrange(0, len(self.attacks))]
        self.strength = strength

        if self.life > 0 and target.life > 0:
            
            rich.print(f'[green]{self.name}[/]({self.life}) attack [red]{target.name}[/]({target.life}) with a [blue]{blow}[/] strength {strength}')
            target.take_damage(self.strength)
    
        else:
            rich.print(f'[green]The attack {self.name} -> {target.name} cannot happen[/]')

        if self.life < 0:
            rich.print(f'[red]{self.name} has fallen[/]')

        elif target.life < 0:
            rich.print(f'[red]{target.name} has fallen[/]')


    def take_damage(self, strength = 0):
        """
        Applies a random amount of damage, up to the given strength, and resets life to 0 if it drops below zero.

        Aplica uma quantidade aleatória de dano, até o valor de força informado, e zera a vida se ela ficar abaixo de zero.
        """
        factor = random.randint(0, strength)
        self.life -= factor

        rich.print(f'[blue]{self.name}[/] received [red]{factor} damage[/]')

        if self.life < 0:
            self.life = 0

        
    @abstractmethod
    def heal(self):
        """
        Heals the character. Must be implemented by subclasses.

        Cura o personagem. Deve ser implementado pelas subclasses.
        """
        pass

    def status(self):
        """
        Displays a panel with the character's name, hp, strength, class and known attacks.

        Exibe um painel com nome, vida, força, classe e ataques conhecidos do personagem.
        """
        content = f'\nname: {self.name}'
        content += f'\nhp: {self.life}'
        content += f'\nstrength: {self.strength}'
        content += f'\nclass: {self.__class__.__name__}'

        for blows in self.attacks:
            content += f'\nattack: {blows}'

        panel = Panel(content,title = f'Status {self.name}', title_align = "center")
        rich.print(panel)
        

class Warrior(Character):
    """
    Represents a warrior, a physical fighter who heals by applying a bandage.
    
    Representa um guerreiro, um lutador físico que se cura aplicando uma bandagem.
    """
    def __init__(self, name = '', life = 0):
        """
        Initializes the warrior with name, life points, and physical attacks.

        Inicializa o guerreiro com nome, pontos de vida e ataques físicos.
        """
        super().__init__(name, life)
        self.attacks = ["Punch", "Axe Attack", "Flying Kick"]

    def heal(self):
        """
        Heals the warrior by a random amount using a bandage.

        Cura o guerreiro em uma quantidade aleatória usando uma bandagem.
        """
        factor = random.randint(0, 100)
        self.life += factor
        rich.print(f'A warrior applied a bandage and recovered {factor} health points') 


class Wizard(Character):
    """
    Represents a wizard, a magic user who heals by casting a healing spell.

    Representa um mago, um usuário de magia que se cura conjurando um feitiço de cura.
    """
    def __init__(self, name = '', life = 0):
        """
        Initializes the wizard with name, life points, and magical attacks.

        Inicializa o mago com nome, pontos de vida e ataques mágicos.
        """
        super().__init__(name, life)
        self.attacks = ["Fire ball", "Light magic", "Static Magic"]
        

    def heal(self):
        """
        Heals the wizard by a random amount using a healing spell.

        Cura o mago em uma quantidade aleatória usando um feitiço de cura.
        """
        factor = random.randint(0, 100)
        self.life += factor
        rich.print(f'A wizard cast a healing spell and recovered {factor} health points') 

