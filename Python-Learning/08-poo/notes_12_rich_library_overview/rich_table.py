import rich
from rich.table import Table

table = Table(title = 'Price Table: ', title_justify = 'center')
table.add_column('Name: ', justify = 'center', style = 'red')
table.add_column('Price: ', justify = 'center', style = 'yellow')
table.add_row('Pen', '$ 0,20')
table.add_row('PS5', '[green] $ 500,00 [/]')
rich.print(table)