""" Creates and displays a 3x3 matrix with values entered by the user """

columns = 3
rows = 3
matrix = []


for i in range(rows):
    row = []
    for j in range(columns):
        value = int(input(f'\nEnter the value [{i}][{j}]: '))
        row.append(value)
    matrix.append(row)

for row in matrix:
    print(row)