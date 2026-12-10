"""
Multithreaded TCP server that spawns a dedicated thread for each connected client.

Servidor TCP multithread que cria uma thread dedicada para cada cliente conectado.
"""

import socket
from _thread import start_new_thread

server_socket = socket.socket()

host = '127.0.0.1'
port = 12345
thread_count = 0

try:
    server_socket.bind((host, port))
except socket.error as e:
    print(str(e))

print('Waiting for connection...')
server_socket.listen(5)


def client_thread(connection):
    """
    Handle incoming messages from a single client socket and echo responses back.

    Processa mensagens recebidas de um único socket de cliente e envia respostas de volta.
    """
    connection.send(str.encode('Welcome to the server'))
    while True:
        data = connection.recv(2048)
        reply = 'Hello, I am the server: ' + data.decode('utf-8')
        if not data:
            break
        connection.sendall(str.encode(reply))
    connection.close()


while True:
    client, address = server_socket.accept()
    print(f'Connected to address {address[0]} {address[1]}')
    start_new_thread(client_thread, (client,))
    thread_count += 1
    print(f'Thread number: {thread_count}')

server_socket.close()
