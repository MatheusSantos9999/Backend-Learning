"""
Analyzes annual sales CSV data with pandas, computing monthly, reference, and threshold totals.

Analisa dados anuais de vendas em CSV com pandas, calculando totais mensais, por referência e por limite.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SALES_FILE = DATA_DIR / "sales_last_year.csv"

# Note: sales_last_year.csv uses semicolon separators and Portuguese column headers
# (PEDIDO, PRODUTO, QUANTIDADE, PREÇO UNITÁRIO, DATA E HORA COMPRA, CIDADE, CÓDIGO CLIENTE).
sales_df = pd.read_csv(
    filepath_or_buffer=SALES_FILE, sep=";", encoding="utf-8-sig"
)

# Optional null-value diagnostics:
# print(sales_df.isna().sum())
# print(sales_df[sales_df.isna().any(axis=1)])

# Extract the month from the purchase timestamp string (DD/MM/YYYY HH:MM)
sales_df["Month"] = sales_df["DATA E HORA COMPRA"].str[3:5]
sales_df["Month"] = pd.to_numeric(sales_df["Month"])

# Build a YYYYMM reference column combining year and month
sales_df["Reference"] = (
    sales_df["DATA E HORA COMPRA"].str[6:10]
    + sales_df["DATA E HORA COMPRA"].str[3:5]
)

# Compute line-item total sales:
# 1) Replace decimal commas with dots
sales_df["PREÇO UNITÁRIO"] = sales_df["PREÇO UNITÁRIO"].str.replace(",", ".")

# 2) Convert unit price to numeric
sales_df["PREÇO UNITÁRIO"] = pd.to_numeric(sales_df["PREÇO UNITÁRIO"])

# 3) Multiply quantity by unit price
sales_df["Total"] = sales_df["QUANTIDADE"] * sales_df["PREÇO UNITÁRIO"]

# 4) Display the enriched DataFrame
print(sales_df)
print()


def format_brl(value: float) -> str:
    """
    Format a numeric amount as Brazilian Real (BRL) currency.

    Formata um valor numérico como moeda em Real brasileiro (BRL).
    """
    return (
        "R$ {:,.2f}".format(value)
        .replace(",", "#")
        .replace(".", ",")
        .replace("#", ".")
    )


print(format_brl(100.10))
print()

monthly_totals = sales_df.groupby("Month")["Total"].sum()
print(monthly_totals.apply(format_brl))
print()

reference_totals = sales_df.groupby("Reference")["Total"].sum()
print(reference_totals.apply(format_brl))
print()

# Inspect total number of product records
print("-------------------------------------------------------")
print("Record count:", sales_df["PRODUTO"].count())
print("-------------------------------------------------------")
print()

# Wrap as a DataFrame and print column totals
df = pd.DataFrame(sales_df)
print(df)
print()

print(df.sum(numeric_only=True))
print()

# Calculate the grand total across all rows
grand_total = df["Total"].sum()

print("--------------------------------")
print("Grand Total:", grand_total)
print("Formatted Grand Total:", format_brl(grand_total))
print()

# Display 4 key columns
print(df[["PRODUTO", "QUANTIDADE", "PREÇO UNITÁRIO", "Total"]])
print()

# Accumulate total sales row by row
total_amount = 0

for amount in sales_df["Total"]:
    total_amount += amount

print("Total value is:", format_brl(total_amount))
print()

# Sum order totals above and at/below the R$ 9,000 threshold
above_threshold_total = 0
below_or_equal_total = 0
threshold = 9000

for amount in sales_df["Total"]:
    if amount > threshold:
        above_threshold_total += amount
    else:
        below_or_equal_total += amount

print()
print(
    "Total value above",
    format_brl(threshold) + ":",
    format_brl(above_threshold_total),
)
print()
print("Remaining total (at or below threshold):", format_brl(below_or_equal_total))
print()
