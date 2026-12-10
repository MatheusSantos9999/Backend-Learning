"""
Fetch currency exchange rates as JSON from an HTTP API using the requests library.

Busca cotações de moedas em formato JSON de uma API HTTP usando a biblioteca requests.
"""

import requests

# Send a GET request to fetch USD, EUR, and BTC exchange rates against BRL
response = requests.get('https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL')
print(response)

# Parse the JSON response body into a Python dictionary
response_data = response.json()

print(response_data['USDBRL']['bid'])

# Example POST request with an empty payload
requests.post('https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL', data={})
