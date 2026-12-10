"""
Creates a Dragon class with attributes and methods to display its combat information and status.

Cria uma classe Dragão com atributos e métodos para exibir suas informações de combate e status.
"""

class Dragon:
    """
    Represents an enemy dragon with combat stats and abilities.

    Representa um dragão inimigo com estatísticas de combate e habilidades.
    """
    def __init__(self, name, health, damage, vision, attack, flight):
        """
        Initializes the dragon with its name, combat stats, and abilities.

        Inicializa o dragão com seu nome, estatísticas de combate e habilidades.
        """
        # Attributes receive the parameters passed in
        self.name = name
        self.health = health
        self.damage = damage
        self.vision = vision
        self.attack = attack
        self.flight = flight

    # Methods
    def info(self):
        """
        Returns a summary of the dragon's name, health, and damage.

        Retorna um resumo com o nome, vida e dano do dragão.
        """
        return f'{self.name} has: {self.health} hp, {self.damage} damage'
    
    def status(self):
        """
        Returns a summary of the dragon's active abilities.

        Retorna um resumo das habilidades ativas do dragão.
        """
        return f'vision: {self.vision}, attack: {self.attack}, flight: {self.flight}'
    

red_dragon = Dragon(name = 'Red Dragon', health = 200, damage = 500, vision = True, attack = True, flight = True)
print(red_dragon.info())
print(red_dragon.status())



        

    
        