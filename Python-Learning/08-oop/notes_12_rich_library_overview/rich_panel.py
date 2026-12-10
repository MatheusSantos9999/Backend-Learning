"""
Demonstrates rendering a styled message inside a Panel using the rich library.

Demonstra a exibição de uma mensagem estilizada dentro de um Panel usando a biblioteca rich.
"""

import rich
from rich.panel import Panel

panel = Panel('[white] Test Panel [/] :+1:', title = 'Message', style = 'Red', width = 35)

rich.print(panel)