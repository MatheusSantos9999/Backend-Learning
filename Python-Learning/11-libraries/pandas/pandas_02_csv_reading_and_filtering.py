"""
Demonstrates reading a CSV file with pandas, inspecting metadata, and filtering rows.

Demonstra a leitura de um arquivo CSV com pandas, inspeção de metadados e filtragem de linhas.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"

# Note: fake_data.csv uses Portuguese column headers
# (NOME, EMPRESA, CIDADE, PAIS, CARGO, ENDERECO, EMAIL, DATA_NASCIMENTO, CPF, IDADE).
df = pd.read_csv(DATA_DIR / "fake_data.csv", delimiter=",")
print(df)
print()

# First 5 records
print(df.head())
print()

# Last 5 records
print(df.tail())
print()

# Column metadata and non-null counts
print(df.info())
print()

# Data types of each column
print(df.dtypes)
print()

# Replace the default RangeIndex with the CPF column
new_index = df["CPF"]
df.index = new_index
print(df)
print()

# Optional exports: save the DataFrame to Excel or Parquet
# df.to_excel(DATA_DIR / "fake_data.xlsx", index=False)
# print("Excel file generated successfully")
# df.to_parquet(DATA_DIR / "fake_data.parquet", index=False)

# Access a single column (Series) from the DataFrame
print(df["NOME"])
print()

# Access multiple columns at once
print(df[["NOME", "CIDADE", "IDADE"]])
print()

print("Total records:", df["NOME"].count())
print()

# Filter rows where age is greater than 80
over_80_years = df[df["IDADE"] > 80]
print(over_80_years)
print("Shape:", over_80_years.shape)
print()

# Filter rows matching either of two cities using isin()
barbosa_porto_method1 = df[df["CIDADE"].isin(["Porto", "Barbosa"])]
print(barbosa_porto_method1)
print("Shape:", barbosa_porto_method1.shape)

# Equivalent filter using the bitwise OR operator (|)
barbosa_porto_method2 = df[(df["CIDADE"] == "Porto") | (df["CIDADE"] == "Barbosa")]
print(barbosa_porto_method2)
print("Shape:", barbosa_porto_method2.shape)
print()

# Filter rows and select a specific column with loc
people_over_90 = df.loc[df["IDADE"] > 90, "NOME"]
print(people_over_90)
print("Shape:", people_over_90.shape)
print()
