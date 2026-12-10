"""
Demonstrates integer-position row, column, and slice selection with DataFrame.iloc in pandas.

Demonstra seleção de linhas, colunas e fatias por posição inteira com DataFrame.iloc no pandas.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SUBJECTS_FILE = DATA_DIR / "subjects.xlsx"

# iloc locates data by zero-based integer row and column positions.
# Slices include the start index and exclude the end index.
df = pd.read_excel(SUBJECTS_FILE)
print(df)
print()

# Select the first row
print(df.iloc[0])
print()

# Select the last row
print(df.iloc[-1])
print()

# Select multiple rows by positional slice
print(df.iloc[:2])
print()

print(df.iloc[1:3])
print()

# Select the last record as a DataFrame
print(df.iloc[-1:])

# Select the cell at row index 1, column index 2
print("Grade:", df.iloc[1, 2])
print()

# Select the first 2 rows and the first column
print(df.iloc[:2, :1])
print()

# Select all rows of the first column
print(df.iloc[:, 0])
print()

# Select all columns of row index 2
print(df.iloc[2, :])

# Update a single cell by integer position
df.iloc[1, 2] = 10
print(df)
print()

# Select a slice of rows (indices 1 to 2) across all columns
row_slice = df.iloc[1:3, :]
print(row_slice)
print()
