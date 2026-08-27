""" Calculates the first 10 terms of an arithmetic progression """

first_term = int(input('Enter the first term of the arithmetic progression: '))
common_difference = int(input('Enter the common difference of the arithmetic progression: '))

n = 0
terms = first_term - common_difference

while n < 11:
  n += 1

  terms += common_difference
  
  print(f'{terms}')
