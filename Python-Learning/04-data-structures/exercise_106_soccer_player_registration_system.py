""" Registers soccer players and tracks how many goals they scored in each match played """

player_info = []
while True:

    name = str(input('\nEnter the player name: '))
    matches_played = (int(input('\nEnter how many matches the player played: ')))
    goals_list = []
    goal_count = 0

    for i in range(1, matches_played + 1):
        goals = int(input(f'\nHow many goals were scored in match {i}: '))
        goals_list.append(goals)

    player_data = {
        'player_name': name,
        'matches_played': matches_played,
        'goals_per_match': goals_list,
        'goal_count': sum(goals_list)
    }

    player_info.append(player_data)
    

    keep_going = ''
    while keep_going != 's' and keep_going != 'n':
        keep_going = input('\nTo continue enter [s], to stop enter [n]: ').lower()
    
    if keep_going == 'n':
        break

for entry in player_info:
    for k, v in entry.items():
        print(f'{k} : {v}')
    print()