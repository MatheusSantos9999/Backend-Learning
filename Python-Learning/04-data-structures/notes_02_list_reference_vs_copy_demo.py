
"""
# Demonstrates various list methods and shows the difference between referencing and copying a list


# list= ['hamburger', 'pizza', 'pineapple', 'candy']

# append adds new values to the list (adds at the end of the list)
# insert adds elements at any position
# unlike tuples, lists are mutable

# list.append('pillow')

# list.insert(0,'juice')

# these are methods to remove an item from the list (pop is generally used to remove the last element)
# del list[3]
# list.pop(3)
# list.remove('juice')

# this is a verification method to check if the item really exists in the list before removing it
# if 'pizza ' in list:
#   snack.remove('pizza')

# it's also possible to create lists like this:
# values = list(range(4,11))

# sorts all the values:
# values.sort()

# sorts in reverse order:
# values.sort(reverse=True)

# gets the length of the list
# len(list)
# print(list)

# values = []


# for count in range(0,5):
    #values.append(int(input('\nEnter a value: ')))

# for c, v in enumerate(values):
    #print(f'\nAt position {c} I found the value {v}')

# print('\nreached the end of the list')

a = [2,5,7,8]
b = [7,8,9,1]

# from the moment one list is set equal to another, Python creates a reference between them
b = a

# to actually copy, you should do this, which takes all values from a and puts them into b:
# b = a[:]

# b[2] = 8

# print(a)
# print(b)
"""