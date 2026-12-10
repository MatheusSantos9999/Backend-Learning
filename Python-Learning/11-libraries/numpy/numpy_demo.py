"""
Demonstrates NumPy array creation, reshaping, boolean filtering, and operations.

Demonstra criação, remodelagem, filtragem booleana e operações com arrays NumPy.
"""

# NumPy provides multidimensional array structures and fast vectorized operations:
# 1D array: [1][2][3][4]
# 2D array: [1][2][3]  (similar to a table)
#           [4][5][6]
#           [7][8][9]
#
# Key characteristics of standard NumPy arrays:
# - All elements share the same data type (dtype).
# - Once created, the total size of an array is fixed.
# - The shape must be rectangular (every row has the same length).
#
# Reference: https://numpy.org/doc/stable/user/absolute_beginners.html

import numpy as np  # Numerical Python (NumPy)

print()

# Create a 1D array from a Python list
array_a = np.array([1, 2, 3, 4])
print(array_a)
print(array_a[1])  # Print element at index 1
print()

# Update array elements in place
array_a[0] = 100
array_a[1] = 101
print(array_a)
print()

# Slice from index 1 to the end of the array
print(array_a[1:])
print()

# Create a 2D array (matrix)
matrix_b = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix_b)

# Array attributes
print("Number of dimensions (ndim):", matrix_b.ndim)
print("Elements per dimension (shape):", matrix_b.shape)
print("Total element count (size):", matrix_b.size)
print("Stored data type (dtype):", matrix_b.dtype)
print()

# Basic array creation routines
print("Array of zeros:", np.zeros(9))  # 9 zeros
print("Array of ones:", np.ones(9))  # 9 ones
print("Empty (uninitialized) array:", np.empty(5))  # 5 uninitialized entries
print("Sequential elements:", np.arange(6))  # 0 through 5
print("Spaced elements:", np.arange(100, 151, 5))  # 100 to 150 with step 5
print("Linearly spaced elements:", np.linspace(0, 10, num=5))  # 5 evenly spaced values from 0 to 10
print()

# Concatenate arrays
array1 = np.array([1, 2, 3, 4])
array2 = np.array([5, 6, 7, 8])
array3 = np.concatenate([array1, array2])
print(array3)
print()

# Reshape arrays without changing their data
array4 = array3.reshape(4, 2)  # 4 rows by 2 columns
print(array4)

array5 = np.reshape(array4, (1, 8))  # 1 row by 8 columns
print(array5)
print()

# Boolean indexing and filtering
print(array5[array5 < 4])  # Elements less than 4
print(array5[array5 >= 6])  # Elements greater than or equal to 6
print("Even mask:", array5 % 2 == 0)  # Boolean mask for even elements
print("Even numbers:", array5[array5 % 2 == 0])  # Filtered even elements
print("Odd mask:", array5 % 2 == 1)  # Boolean mask for odd elements
print("Odd numbers:", array5[array5 % 2 == 1])  # Filtered odd elements
print(array5[(array5 >= 3) & (array5 <= 7)])  # Elements between 3 and 7 inclusive
# Note: & means logical AND, | means logical OR

# Array aggregations and element-wise operations
print("Sum of values:", array5.sum())
print("Element-wise array sum:", [array1 + array2])
print("Element-wise array subtraction:", [array2 - array1])
print("Element-wise array multiplication:", [array1 * array2])
print("Element-wise comparison:", [array1 == array2])
print("Maximum value:", array5.max())
print("Minimum value:", array5.min())
print("Mean of values:", array5.mean())
print("Product of values:", array5.prod())
print("Unique values:", np.unique(array5))
print()
