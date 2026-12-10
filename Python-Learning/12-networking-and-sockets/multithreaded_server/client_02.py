"""
TCP client #2 used to test concurrent connections against the multithreaded local server.

Cliente TCP #2 usado para testar conexões simultâneas com o servidor multithread local.
"""

import socket

client_socket = socket.socket()

host = '127.0.0.1'
port = 12345

print('Waiting for connection...')
try:
    # Reminder: connect establishes a connection to the server
    client_socket.connect((host, port))
except socket.error as e:
    print(str(e))

response = client_socket.recv(1024)
print(response.decode('utf-8'))

while True:
    user_input = input('Say something: ')
    client_socket.send(str.encode(user_input))
    response = client_socket.recv(1024)
    print(response.decode('utf-8'))
