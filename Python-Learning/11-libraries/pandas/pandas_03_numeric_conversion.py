"""
Demonstrates converting string Series and DataFrame columns to numeric types in pandas.

Demonstra a conversão de Series e colunas de texto em tipos numéricos no pandas.
"""

import pandas as pd

# Create a Series containing numeric strings and convert them to numbers
text_series = pd.Series(["1.0", "2", "-3", "4", "5.5", "6.7"])
numeric_values = pd.to_numeric(text_series)
values_sum = numeric_values.sum()
print()

print("Series converted to numbers:")
print(numeric_values)
print()
print("Sum of values:", values_sum)

# Example 2: convert multiple string grade columns and compute row averages
data = {
    "Subject": ["Mathematics", "History", "Biology"],
    "Grade1": ["8.8", "7.5", "10"],
    "Grade2": ["8.9", "8.6", "10"],
    "Grade3": ["10", "8.8", "10"],
    "Grade4": ["10", "10", "10"],
}

df = pd.DataFrame(data)

# Convert all grade columns from strings to numeric values
grade_columns = ["Grade1", "Grade2", "Grade3", "Grade4"]
df[grade_columns] = df[grade_columns].apply(pd.to_numeric)

# Compute the row-wise mean across the grade columns
df["Average"] = df[grade_columns].mean(axis=1)
print("DataFrame with converted grades and calculated average:")
print(df)
print()
