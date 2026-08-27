""" Calculates the factorial of a number entered by the user """

number = int(input('Enter a number to calculate its factorial: '))

result = 1
count = number

while count > 0:
  
  result *= count
  count -= 1

  print(result)


    
    
   