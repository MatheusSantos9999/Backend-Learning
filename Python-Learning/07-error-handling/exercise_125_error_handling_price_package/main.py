"""
Imports a custom package to read price data with error handling and display a formatted table.

Importa um pacote personalizado para ler dados de preço com tratamento de erros e exibir uma tabela formatada.
"""

from price_read_package import money_reader


price_prompt = '\nEnter the price: $ '
increase_prompt = '\nEnter the increase percentage: '
decrease_prompt = '\nEnter the decrease percentage: '
condition_prompt = '\nDo you want to show the table with numbers using a comma or a period? with comma enter [1], with period enter [2]: '

money_reader.read_money(price_prompt, increase_prompt, decrease_prompt, condition_prompt)