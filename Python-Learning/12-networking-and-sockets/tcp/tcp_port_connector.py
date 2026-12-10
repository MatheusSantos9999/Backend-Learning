"""
Simple TCP port connectivity checker that connects to a user-specified host and port.

Verificador simples de conectividade de porta TCP que se conecta a um host e porta informados pelo usuário.
"""

import socket
import sys

# s = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

try:
    sock = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
except socket.error as err:
    print('Failed to create a socket')
    print(f'Reason: {err}')
    sys.exit()
print('Socket created')

target_host = input('Enter the target host name to connect: ')
target_port = input('Enter the target port: ')

try:
    sock.connect((target_host, int(target_port)))
    print(f'Socket connected to: {target_host} on port: {target_port}')
    sock.shutdown(2)
except socket.error as err:
    print(f'Failed to connect to {target_host} on port {target_port}')
    print(f'Reason: {err}')
    sys.exit()
