""" Checks whether the name entered by user contains "Silva" """

name = input('Enter your full name: ').strip()


verified_name = name.upper()


if ({'SILVA' in name}):
    print('Your name contains Silva')
else:
    print('Your name does not contain Silva')