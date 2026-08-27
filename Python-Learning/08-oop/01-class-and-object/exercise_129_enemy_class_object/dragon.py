"""
Creates a Dragon class with attributes and methods to display its combat information and status.

Cria uma classe Dragão com atributos e métodos para exibir suas informações de combate e status.
"""

class Dragon:
    """
    Represents an enemy dragon with a combat stats and abilities.
    
    Representa um dragão inimigo com estatísticas de combate e habilidades.
    """
    def __init__(self, name, health, damage, vision, attack, flight): 
        # Attributes receive the parameters passed in
        # Os atributos recebem os parâmetros passados
        self.name = name
        self.health = health
        self.damage = damage
        self.vision = vision
        self.attack = attack
        self.flight = flight

    #Métodos
    def info(self):
        return f'{self.name} has: {self.health} hp, {self.damage} damage'
    
    def status(self):
        return f'vision: {self.vision}, attack: {self.attack}, flight: {self.flight}'
    

red_dragon = Dragon(name = 'Red Dragon', health = 200, damage = 500, vision = True, attack = True, flight = True)
print(red_dragon.info())
print(red_dragon.status())



        

    
        