"""
Demonstrate opening, writing, and reading text files with and without a context manager.

Demonstra como abrir, escrever e ler arquivos de texto com e sem gerenciador de contexto.
"""

from pathlib import Path

SAMPLE_FILE = Path(__file__).resolve().parent / 'sample_file.txt'

# Without a context manager (manual open and close)
file_handle = open(SAMPLE_FILE, 'w', encoding='utf-8')  # Pass the file path and opening mode (read, write, etc.)
file_handle.write('Writing text to a file manually.')
file_handle.close()

# With a context manager (`with` automatically closes the file when the block exits)
with open(SAMPLE_FILE, 'w', encoding='utf-8') as file_handle:
    file_handle.write('Hello, how are you doing?')

with open(SAMPLE_FILE, 'r', encoding='utf-8') as file_handle:
    print(file_handle.read())
