""" Creates a 3x3 matrix and calculates the sum of even numbers, the highest value in row 2, and the sum of column 1 """

columns = 3
rows = 3
matrix = []
total_sum = 0


for i in range(rows):
    row = []

    for j in range(columns):
        value = int(input(f'\nEnter a value [{i}][{j}]: '))
        row.append(value)

        if value % 2 == 0:
            total_sum += value
  
    matrix.append(row)


highest_second_row = 0
count = 0


for values in matrix[1]:
    
    count += 1

    if count == 0:
        highest_second_row = values
    
    if values > highest_second_row:
        highest_second_row = values
 
first_column_sum = 0

for values2 in matrix:

    first_column_sum += values2[0]


print(f'\nThe sum of all even numbers is: {total_sum}')
print(f'\nThe highest value in the second row is {highest_second_row}')
print(f'\nThe sum of all values in the first column is {first_column_sum}')