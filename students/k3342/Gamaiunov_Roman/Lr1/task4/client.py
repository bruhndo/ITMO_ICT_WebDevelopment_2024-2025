import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode()

            if not message:
                break

            print(message)

        except:
            break


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

name = input("Введите имя: ")
client_socket.send(name.encode())

thread = threading.Thread(
    target=receive_messages,
    args=(client_socket,)
)

thread.start()

while True:
    message = input()

    client_socket.send(message.encode())

    if message == "/exit":
        break

client_socket.close()