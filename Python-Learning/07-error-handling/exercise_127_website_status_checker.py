"""
Checks whether a website is online, handling different types of connection errors.

Verifica se um site está online, tratando diferentes tipos de erros de conexão.
"""

import requests

try:
    response = requests.get('https://example.com/')

    if response.status_code == 200:
        print('The website is online')
    else:
        print(f'Website unavailable, error: {response.status_code} ')

except requests.exceptions.ConnectionError:
    print('Connection unavailable')

except requests.exceptions.ConnectTimeout:
    print('The connection took too long to respond')

except requests.exceptions.RequestException:
    print('Unknown connection error')