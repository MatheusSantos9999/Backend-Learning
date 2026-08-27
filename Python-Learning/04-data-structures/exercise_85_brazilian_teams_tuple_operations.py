""" Performs slicing, sorting and index lookup operations on a tuple of Brazilian football teams """

brazilian_teams = ('Palmeiras', 'Flamengo', 'São Paulo', 'Fluminense', 'Bahia', 'Athletico-PR',
                     'Coritiba', 'Atlético-MG', 'Bragantino', 'EC Vitória', 'Botafogo', 'Grêmio',   
                     'Vasco de Gama', 'Internacional', 'Santos', 'Corinthians', 'Cruzeiro', 'Remo',  
                     'Chapecoense','Mirassol')


print(f'The first five are: {brazilian_teams[0:5]}')
print(f'The last 4 are: {brazilian_teams[-4:]}')
print(sorted(brazilian_teams))
position = brazilian_teams.index("Chapecoense") + 1
print(f'Chapecoense is in position {position}')