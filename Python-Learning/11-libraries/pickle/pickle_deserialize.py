"""
Demonstrates deserializing a Python list from disk using the pickle module.

Demonstra a desserialização de uma lista Python do disco utilizando o módulo pickle.
"""

from pathlib import Path
import pickle as pk

INPUT_FILE = Path(__file__).resolve().parent / "items.pkl"

# Open the pickle file in read-binary ('rb') mode and restore the saved object
with open(INPUT_FILE, "rb") as file:
    loaded_items = pk.load(file)

print(loaded_items)

# Note: pickle does not create a live link between scripts.
# Changes made in pickle_serialize.py only appear here after re-running
# pickle_serialize.py so that the shared items.pkl snapshot is updated.
