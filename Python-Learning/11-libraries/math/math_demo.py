"""
Demonstrates Python's standard math module functions and basic import patterns.

Demonstra funções do módulo padrão math do Python e padrões básicos de importação.
"""

# Common ways to import a module in Python:
# Option 1: import math
# Option 2: import math as m  (assign an alias)
# Option 3: from math import *  (import all symbols directly)
# Option 4: from math import pi  (import only a specific symbol)

import math as m
import random as rd

print("PI:", m.pi)

# Truncate decimal places toward zero
print("Trunc:", m.trunc(3.324454))

# Round up to the nearest integer
print("Ceil:", m.ceil(3.23552235))

# Number of ways to choose 15 items from 25 without order or repetition
print("Comb:", m.comb(25, 15))

# Round down to the nearest integer
print("Floor:", m.floor(3.4223235))

# Compute the square root
print("SQRT:", m.sqrt(1890))

# Compute the cube root
print("Cube Root (cbrt):", m.cbrt(300))

# Compute exponentiation
print("Power:", m.pow(2, 8))

# Floating-point Not a Number (NaN) constant
print("NaN:", m.nan)

# Reference: https://docs.python.org/3/library/math.html

# Draw 6 random integers between 1 and 60
for _ in range(1, 7):
    print(rd.randint(1, 60))
