import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect((SERVER_HOST, SERVER_PORT))

a = input("Введите первый катет: ")
b = input("Введите второй катет: ")

message = f"{a} {b}"

client_socket.send(message.encode())

data = client_socket.recv(1024).decode()

print("Гипотенуза: ", data)

client_socket.close()