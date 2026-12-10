"""
Basic UDP server that listens for incoming datagrams and responds to each sender.

Servidor UDP básico que escuta datagramas recebidos e responde a cada remetente.
"""

import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 56789))

while True:
    data, addr = server_socket.recvfrom(4096)
    print(str(data))
    message = 'Hello I am UDP Server'.encode('utf-8')
    server_socket.sendto(message, addr)
