import rich
from rich.panel import Panel

caixa = Panel('[white] Test Panel [/] :+1:', title = 'Message', style = 'Red', width = 35)

rich.print(caixa)