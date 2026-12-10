"""
Interactive TCP client that sends payloads to a local server and prints its replies.

Cliente TCP interativo que envia mensagens a um servidor local e imprime as respostas.
"""

import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 12345))
payload = 'Hey Server'

try:
    while True:
        client_socket.send(payload.encode('utf-8'))
        data = client_socket.recv(1024)
        print(str(data))
        user = input('Want to send more data to the server? [y] for yes [n] for no: ').lower().strip()

        if user == 'y':
            payload = input('Enter payload: ')
        else:
            break
except KeyboardInterrupt:
    print('Exited by user')

client_socket.close()
