"""
Demonstrates enhanced exception tracebacks in the terminal using rich.traceback.install().

Demonstra tracebacks de exceções aprimorados no terminal usando rich.traceback.install().
"""

# from rich.traceback import Traceback
from rich.traceback import install
install()

def division (x, y):
    """
    Divides x by y and returns the result.

    Divide x por y e retorna o resultado.
    """
    d = x/y
    return d

value = division(50,0)

print(value)

