"""
Basic single-threaded TCP server that receives UTF-8 messages and replies to each client.

Servidor TCP básico single-thread que recebe mensagens UTF-8 e responde a cada cliente.
"""

import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 12345))
server_socket.listen(5)

while True:
    print('Server waiting for connection')
    client_socket, addr = server_socket.accept()
    print('Client connected from', addr)
    while True:
        data = client_socket.recv(1024)
        if not data:
            break
        print(f"Received from client: {data.decode('utf-8')}")
        try:
            client_socket.send(bytes('Hey client', 'utf-8'))
        except OSError:
            print('Exited by the user')

    client_socket.close()

server_socket.close()
