"""
Demonstrates serializing a Python list to disk using the pickle module.

Demonstra a serialização de uma lista Python em disco utilizando o módulo pickle.
"""

from pathlib import Path
import pickle as pk

# Pickle serializes Python objects into a binary file so they can be restored later
OUTPUT_FILE = Path(__file__).resolve().parent / "items.pkl"

items = ["ProductA", "ProductB", "ProductC"]

# Open the destination file in write-binary ('wb') mode and dump the object into it
with open(OUTPUT_FILE, "wb") as file:
    pk.dump(items, file)
