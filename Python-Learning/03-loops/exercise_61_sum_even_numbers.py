""" Sums the even numbers """

sum_value = 0

for i in range (0,7,1):

    if i % 2 == 0:
        sum_value += i
        print(sum_value)