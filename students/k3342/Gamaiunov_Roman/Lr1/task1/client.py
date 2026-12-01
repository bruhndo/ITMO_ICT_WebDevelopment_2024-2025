import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client_socket.sendto(b"Hello, server", (SERVER_HOST, SERVER_PORT))

data, server_address = client_socket.recvfrom(1024)

message = data.decode()
print(f"Server says: {message}")

client_socket.close()