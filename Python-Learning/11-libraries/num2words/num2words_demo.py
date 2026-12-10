"""
Demonstrates converting numbers and currency amounts into words with num2words.

Demonstra a conversão de números e valores monetários por extenso com num2words.
"""

from num2words import num2words as nw

# Spelling out numbers in multiple languages and formats
print()

print(nw(10))  # Spell out 10 in English (default)
print(nw(10, "ordinal"))
print(nw(10, lang="pt_BR"))  # Spell out 10 in Brazilian Portuguese
print(nw(10, "ordinal", lang="pt_BR"))
print(nw(1231.88, lang="pt_BR"))
print()

# Spelling out currency values and multilingual examples
print(nw(1300.87, lang="pt_BR"))
# Manual Brazilian Real wording before using built-in currency formatting
print(nw(1300, lang="pt_BR"), "reais")
print(nw(1300, lang="pt_BR"), "reais e", nw(88, lang="pt-BR"), "centavos")
print(nw(1300.88, lang="pt_BR", to="currency"))
print(nw(125.66, lang="pt_BR", to="currency"))
print(nw(1300.88, lang="es-ES", to="currency"))
print(nw(1380.88, lang="ko"))
print(nw(1300.88, lang="ja"))
print(nw(1300.88, lang="ru"))
print(nw(2024, lang="pt_BR", to="year"))
print()

# Reference: https://pypi.org/project/num2words/
