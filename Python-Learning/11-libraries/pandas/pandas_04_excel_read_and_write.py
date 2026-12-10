"""
Demonstrates reading Excel workbooks, calculating grade averages, and writing updates with pandas.

Demonstra leitura de planilhas Excel, cálculo de médias de notas e gravação de atualizações com pandas.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SUBJECTS_FILE = DATA_DIR / "subjects.xlsx"

# Note: subjects.xlsx uses Portuguese column headers
# (Disciplina, Nota1, Nota2, Nota3, Nota4, Media, Aprovado) and sheet name "Resultado".
df = pd.read_excel(SUBJECTS_FILE)

# Convert grade columns to numeric values and calculate row-wise averages
grade_columns = ["Nota1", "Nota2", "Nota3", "Nota4"]
df[grade_columns] = df[grade_columns].apply(pd.to_numeric)
df["Media"] = df[grade_columns].mean(axis=1)

# Optional: save the updated DataFrame to a separate Excel file
# df.to_excel(DATA_DIR / "subjects_updated.xlsx", index=False)
# print(df)
# print("Grades saved to subjects_updated.xlsx")
# print()

# Read the workbook again and write the computed result back to the same file
df2 = pd.read_excel(SUBJECTS_FILE)
grade_columns_2 = ["Nota1", "Nota2", "Nota3", "Nota4"]
df2[grade_columns_2] = df2[grade_columns_2].apply(pd.to_numeric)
df2["Media"] = df2[grade_columns_2].mean(axis=1)

with pd.ExcelWriter(
    SUBJECTS_FILE, engine="openpyxl", mode="a", if_sheet_exists="overlay"
) as writer:
    df2.to_excel(writer, index=False, sheet_name="Resultado")
print("Grades converted and saved to subjects.xlsx")
print()

# Classify each row as passing or failing in the "Aprovado" column
excel_data = pd.read_excel(SUBJECTS_FILE)
print(excel_data.shape)
print()

for index, row in excel_data.iterrows():
    if row["Media"] > 5:
        excel_data.loc[index, "Aprovado"] = "Yes"
    else:
        excel_data.loc[index, "Aprovado"] = "No"

print(excel_data)

with pd.ExcelWriter(SUBJECTS_FILE, engine="openpyxl") as writer:
    excel_data.to_excel(writer, sheet_name="Resultado", index=False)
print("Done")
print()
