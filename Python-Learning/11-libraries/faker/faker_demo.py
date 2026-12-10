"""
Demonstrates synthetic data generation with Faker and CSV export via pandas.

Demonstra a geração de dados sintéticos com Faker e exportação para CSV com pandas.
"""

from pathlib import Path

from faker import Faker
import pandas as pd


# Configure Faker with the pt-BR locale (required for Brazilian providers like cpf/rg/bairro)
fake = Faker(locale="pt-BR")

# Multilingual Faker instance to generate data across multiple locales
fake_multilingual = Faker(locale=["pt-BR", "es-ES", "en-US"])

# Generate a random text paragraph
print(fake.text())

# Generate a full address
print(fake.address())

# Generate a private-domain email address
print(fake.ascii_email())

# Generate a free-provider email address
print(fake.ascii_free_email())

# Generate a random MAC address
print(fake.mac_address())

for _ in range(0, 3):
    print(fake.name())

print()

for _ in range(10):
    print(fake.name_female())
print()

# Additional Faker providers
print(fake.random_letter())
print()

# Generate a specified number of random letters
print(fake.random_letters(8))
print()

# Generate a non-zero random digit
print(fake.random_digit_not_null())
print()

# Generate a random year
print(fake.year())
print()

# Generate a random date
print(fake.date())
print()

# Generate a random date and time
print(fake.date_time())
print()

# Generate a random time
print(fake.time())
print()

# Generate a random URL
print(fake.url())
print()

# Generate a random image URL
print(fake.image_url())
print()

# Generate a random Brazilian CPF (taxpayer ID)
print(fake.cpf())
print()

# Generate a random Brazilian RG (identity number)
print(fake.rg())
print()

# Generate a random cell phone number
print(fake.cellphone_number())
print()

# Generate a random neighborhood (pt-BR Faker provider)
print(fake.bairro())
print()

# Generate a random city
print(fake.city())
print()

# Practical usage: collect generated records into lists and build a DataFrame
names = []
companies = []
cities = []
countries = []
jobs = []
addresses = []
emails = []
birth_dates = []
cpfs = []
ages = []

for _ in range(0, 2000):
    names.append(fake.name())
    companies.append(fake.company())
    cities.append(fake.city())
    countries.append(fake.country())
    jobs.append(fake.job())
    addresses.append(fake.street_address())
    emails.append(fake.free_email())
    birth_dates.append(fake.date_of_birth())
    cpfs.append(fake.cpf())
    ages.append(fake.random_number(digits=2))

# Build a DataFrame using the Portuguese CSV headers expected by fake_data.csv
# and pandas_02_csv_reading_and_filtering.py
df = pd.DataFrame(
    {
        "NOME": names,
        "EMPRESA": companies,
        "CIDADE": cities,
        "PAIS": countries,
        "CARGO": jobs,
        "ENDERECO": addresses,
        "EMAIL": emails,
        "DATA_NASCIMENTO": birth_dates,
        "CPF": cpfs,
        "IDADE": ages,
    }
)

print(df)

# Save the DataFrame to CSV without writing the index column
OUTPUT_CSV = (
    Path(__file__).resolve().parent.parent / "pandas" / "data" / "fake_data.csv"
)
df.to_csv(OUTPUT_CSV, index=False)
