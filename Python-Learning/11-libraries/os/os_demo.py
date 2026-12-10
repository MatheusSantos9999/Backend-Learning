"""
Demonstrates OS inspection, environment variables, path helpers, and directory operations.

Demonstra inspeção do SO, variáveis de ambiente, manipulação de caminhos e operações com diretórios.
"""

import os

# Operating system identifier ('nt' for Windows, 'posix' for Unix-like systems)
print(os.name)
print(os.environ.get("username"))  # Currently logged-in username
print(os.environ.get("path"))  # System PATH entries
print(os.environ.get("computername"))  # Machine name
print()

# List all available environment variable keys and values
for param in os.environ:
    print("param:", f"{param}: {os.environ.get(param)}")
print()

drive = "c:\\"
folder_a = "temp"
folder_b = "can_delete"

# Join path segments safely into a full path
print(os.path.join(drive, folder_a, folder_b))
print(os.getcwd())  # Current working directory
print()

full_path = os.path.join(os.getcwd(), "os_demo.py")
print("Path + file....:", full_path)
print("Directory only...:", os.path.dirname(full_path))
print("Current directory symbol:", os.curdir)
print("File name only:", os.path.basename(full_path))

# Check whether a directory exists, then toggle creating/removing it
folder_name = "temp"
target_path = os.path.join(os.getcwd(), folder_name)
print("Does path exist?", os.path.exists(target_path))
print()

if os.path.exists(target_path):
    print("The folder exists...")
    os.rmdir(folder_name)  # Remove the empty directory
    print("The folder was deleted...")
else:
    print("The folder does not exist...")
    os.mkdir(folder_name)  # Create the directory
    print("The folder was created...")

# Inspect path types
print(os.path.isdir(target_path))  # True if it is an existing directory
print(os.path.isdir(full_path))  # False because full_path points to a file
print(os.path.isfile(full_path))
print()

# Change the current working directory
if os.path.exists(target_path):
    os.chdir(folder_name)
    print("Current directory:", os.getcwd())
else:
    print("Path not found")
    os.chdir("../")  # Move up one level in the directory hierarchy
    print(os.getcwd())
