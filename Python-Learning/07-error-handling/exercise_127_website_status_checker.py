""" Checks whether a website is online, handling different types of connection errors """

import requests

try:
    response = requests.get('https://pudim.com.br/')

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