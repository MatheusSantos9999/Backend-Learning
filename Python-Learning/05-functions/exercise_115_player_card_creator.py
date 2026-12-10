"""
Registers soccer players and creates a formatted card containing their name and goals scored.

Registra jogadores de futebol e cria uma ficha formatada contendo o nome e os gols marcados.
"""

import os
goals_scored = 0


def player_card(name='unknown', goals=0):
    """
    Creates a formatted string containing a player's data.

    Cria uma string formatada contendo os dados de um jogador.

    Args:
        name (str): The player's name.
        goals (int): The number of goals scored by the player.

    Returns:
        str: A formatted string containing the player's data.
    """

    player_data = {
        'player': name,
        'goals_scored': goals

    }

    player_data['player'] = name
    player_data['goals_scored'] = goals

    result = ' '
    for k, v in player_data.items():
        result += f'{k} : {v}\n'
    return(result)


while True:


    name = input('\nPlayer name: ').strip()
    goals_input = input('\nGoals scored: ')

    if goals_input.isnumeric():
        goals_scored = int(goals_input)
    else:
        goals_scored = 0

    if name == '':
        player = player_card(goals=goals_scored)
    else:
        player = player_card(name, goals_scored)

    print(f'\n{player}')

    keep_going = ''
    while True:
        keep_going = input('\nEnter [y] if you want to continue or enter [n] if you want to stop: ')
        if keep_going in 'yn':
            break
    if keep_going == 'n':
        break


