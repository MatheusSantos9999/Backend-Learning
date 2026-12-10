"""
Overview of Python file opening modes (read, append, and write) using context managers.

Visão geral dos modos de abertura de arquivos em Python (leitura, acréscimo e escrita) usando gerenciadores de contexto.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_FILE = BASE_DIR / 'sample_file.txt'
SALES_FILE = BASE_DIR / 'sample_sales.txt'

# Use the `with` statement when opening files or managed resources
# (files, browsers, database connections, network sessions, etc.).

# Read mode ('r'):
# with open(SAMPLE_FILE, 'r', encoding='utf-8') as f:
#     text = f.read()
#     print(text)

# Append mode ('a') - adds new content to the end of the file:
# with open(SAMPLE_FILE, 'a', encoding='utf-8') as f:
#     f.write('\nlira, 5200')

# Write mode ('w') - creates a new file or overwrites an existing one:
with open(SALES_FILE, 'w', encoding='utf-8') as f:
    f.write('\nlira, 5200')

# This is equivalent to:
# file_obj = open(file_path, mode)
# By convention, `f` is short for file.

# The three primary file opening modes:
# - Read mode ('r'): opens the file for reading only (cannot modify it).
# - Append mode ('a'): appends data to the end of the file; include '\n'
#   explicitly if the new entry should start on a new line.
# - Write mode ('w'): creates a file from scratch (truncating it if it already exists).

# Data extracted from the file into a Python variable can still be used and edited
# outside the `with` block, whereas operations on the file object `f` itself
# must stay inside the `with` block before it closes.
