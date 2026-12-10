"""
Introduces pandas Series and DataFrames, column operations, and summary statistics.

Introduz Series e DataFrames no pandas, operações com colunas e estatísticas descritivas.
"""

# Official documentation: https://pandas.pydata.org/

import pandas as pd

# Create a DataFrame from a Python dictionary
people_data = {
    "Name": ["Alessandro", "Marcia", "Amanda", "André"],
    "Age": [51, 50, 40, 50],
    "Gender": ["M", "F", "F", "M"],
}

# Build a 2D tabular DataFrame (rows and columns)
df = pd.DataFrame(people_data)
print(df)
print()

# Each column of a DataFrame is a Series with an automatically generated index
# Extract a single Series from the DataFrame
print(df["Name"])
print()

# Create a standalone Series with custom index labels
values = [1, 2, 3, 4]
values_series = pd.Series(values, index=["a", "b", "c", "d"])
print(values_series)
print()

# Access the first element by its custom label
print("First element:", values_series["a"])
print()

# Create a new Series and append it as a column to the DataFrame
birth_day = pd.Series([11, 7, 7, 12])
print("Birth Day\n", birth_day)
print()

df["Birth Day"] = birth_day
print(df)
print()

# Common Series and DataFrame aggregation methods
print("Oldest age:", df["Age"].max())
print("Youngest age:", df["Age"].min())
print("Number of names:", df["Name"].count())
print("Average age:", df["Age"].mean())
print("Sum of ages:", df["Age"].sum(), "years")
print("Sorted ages:\n", df["Age"].sort_values())

# Full descriptive statistics summary
print(df.describe())
