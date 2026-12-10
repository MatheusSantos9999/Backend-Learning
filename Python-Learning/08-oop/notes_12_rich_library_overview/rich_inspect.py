"""
Demonstrates rich.inspect() to display detailed information about Python's built-in int type.

Demonstra rich.inspect() para exibir informações detalhadas sobre o tipo nativo int do Python.
"""

from rich import inspect

inspect(int, all = True)