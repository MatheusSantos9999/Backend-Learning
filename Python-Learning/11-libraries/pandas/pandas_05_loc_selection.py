"""
Demonstrates label-based row and conditional selection with DataFrame.loc in pandas.

Demonstra seleção de linhas por rótulo e por condições com DataFrame.loc no pandas.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SUBJECTS_FILE = DATA_DIR / "subjects.xlsx"

# Note: subjects.xlsx uses Portuguese column headers
# (Disciplina, Nota1, Nota2, Nota3, Nota4, Media, Aprovado).
df = pd.read_excel(SUBJECTS_FILE)
print(df)
print()

# loc selects rows and columns using labels and boolean masks.
# Unlike Python slices, label ranges in loc are inclusive of both endpoints.

# Select the first row (label 0)
print(df.loc[0])
print()

# Select rows with labels 0 through 2 (inclusive)
print(df.loc[0:2])
print()

# Optional label/value filter examples (when working with student tables):
# print(df.loc[4])
# print(df.loc[df["Name"] == "Student 123"])
# student_1 = df.loc[df["Name"] == "Student 1"]
# print(student_1)

# Select all rows with an average equal to 5
averages_equal_5 = df.loc[df["Media"] == 5]
print(averages_equal_5)
print()

# Select all rows with an average below 5
averages_below_5 = df.loc[df["Media"] < 5]
print(averages_below_5)
print()

# Select all rows with an average between 5 and 7 (inclusive)
averages_between_5_and_7 = df.loc[(df["Media"] >= 5) & (df["Media"] <= 7)]
print(averages_between_5_and_7)
print()

# Additional filter patterns (combining conditions and substring matching):
# students_1_and_109 = df.loc[(df["Name"] == "Student 1") | (df["Name"] == "Student 109")]
# print(students_1_and_109)
# names_containing_10 = df.loc[df["Name"].str.contains("10", regex=False)]
# print(names_containing_10)
