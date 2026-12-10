"""
Basic UDP client that sends a datagram to a local server and prints the reply.

Cliente UDP básico que envia um datagrama para um servidor local e imprime a resposta.
"""

import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = 'Hello UDP Server'
client_socket.sendto(msg.encode('utf-8'), ('127.0.0.1', 56789))
data, addr = client_socket.recvfrom(4096)
print(str(data))
client_socket.close()
