""" Analyzes the user's name: uppercase, lowercase, total character count and first name length """

name = input('\n Enter your name: ').strip()


print(f'Your name in uppercase is {name.upper()}')


print(f'Your name in lowercase is {name.lower()}')


print(f'Your full name has: {len(name) - name.count(" ")} characters')


print(f'Your first name has: {len(name.split()[0])} characters ')

