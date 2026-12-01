import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("TCP server started")

client_socket, client_address = server_socket.accept()

data = client_socket.recv(1024).decode()

a, b = map(float, data.split())

c = (a ** 2 + b ** 2) ** 0.5

client_socket.send(str(c).encode())