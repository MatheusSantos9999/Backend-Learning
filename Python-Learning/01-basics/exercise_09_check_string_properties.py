""" Receive a value from the user and check its data type and string properties """

value = input('Enter something: ')
print('The primitive type of this value is: : ',type(value))
print('Is the value alphabetic?',value.isalpha())
print('Is the value alphanumeric? ',value.isalnum())
print('Is the value a decimal? ',value.isdecimal())
print('Is the value numeric? ',value.isnumeric())
print('Is the value only uppercase?' ,value.isupper())
print('Is the value only lowercase? ',value.islower())
print('Does the value contain only spaces? ',value.isspace())
print('Is the value capitalized? ',value.istitle())