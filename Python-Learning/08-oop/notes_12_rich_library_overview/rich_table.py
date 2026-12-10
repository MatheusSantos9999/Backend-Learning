"""
Demonstrates creating and printing a formatted price table using rich.table.Table.

Demonstra a criação e impressão de uma tabela de preços formatada usando rich.table.Table.
"""

import rich
from rich.table import Table

table = Table(title = 'Price Table: ', title_justify = 'center')
table.add_column('Name: ', justify = 'center', style = 'red')
table.add_column('Price: ', justify = 'center', style = 'yellow')
table.add_row('Pen', '$ 0,20')
table.add_row('PS5', '[green] $ 500,00 [/]')
rich.print(table)