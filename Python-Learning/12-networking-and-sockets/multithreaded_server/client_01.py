"""
TCP client #1 that connects to the multithreaded local server and exchanges messages.

Cliente TCP #1 que se conecta ao servidor multithread local e troca mensagens.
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
