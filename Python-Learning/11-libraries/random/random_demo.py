"""
Demonstrates random number generation, state saving, sampling, and shuffling.

Demonstra geração de números aleatórios, salvamento de estado, amostragem e embaralhamento.
"""

import random as rd

print()

# Generate a random float in [0.0, 1.0)
print("Number 1:", rd.random())
print()

# Save and restore the internal generator state to reproduce the next value
saved_state = rd.getstate()
print("Number 2:", rd.random())
print()

rd.setstate(saved_state)
print("Number 3:", rd.random())
print()

# Random integer within a half-open range [1, 60)
print("randrange:", rd.randrange(1, 60))
print()

# Draw 6 unique numbers from 0 to 60 without replacement
sample_values = rd.sample(range(61), 6)
print("sample:", sample_values)
print("sorted:", sorted(sample_values))  # Returns a new sorted list without mutating the original
print()

sample_values.sort()  # Sorts the list in place
print("sort:", sample_values)
print()

# Random integer in the inclusive range [1, 68]
print("randint:", rd.randint(1, 68))
print()

# Pick a single random element from an existing sequence
print("choice 1:", rd.choice(sample_values))
print()

# Pick a single random element from an inline list
print("choice 2:", rd.choice(["Item A", "Item B", "Item C", "Item D", "Item E"]))
print()

# Shuffle list elements in place
print("Original list:", sample_values)
rd.shuffle(sample_values)
print()
print("Shuffled:", sample_values)
print()

# Sample 3 unique elements from the list
print("sample (3 items):", rd.sample(sample_values, 3))
print()

# Simulate a 6-number lottery draw (Mega-Sena style)
print("Lottery draw (Mega-Sena):", rd.sample(range(61), 6))
print()

# Reference: https://docs.python.org/3/library/random.html
