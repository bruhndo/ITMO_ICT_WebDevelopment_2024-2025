import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

clients = {}
lock = threading.Lock()


def broadcast(message, sender_socket=None):
    with lock:
        for client_socket in clients:
            if client_socket != sender_socket:
                try:
                    client_socket.send(message.encode())
                except:
                    pass


def handle_client(client_socket, client_address):
    try:
        name = client_socket.recv(1024).decode()

        with lock:
            clients[client_socket] = name

        print(f"{name} connected from {client_address}")
        broadcast(f"{name} joined the chat")

        while True:
            message = client_socket.recv(1024).decode()

            if not message:
                break

            if message == "/exit":
                break

            print(f"{name}: {message}")
            broadcast(f"{name}: {message}", client_socket)

    finally:
        with lock:
            name = clients.pop(client_socket, "Unknown")

        broadcast(f"{name} left the chat")
        print(f"{name} disconnected")

        client_socket.close()


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server started on {HOST}:{PORT}")

while True:
    client_socket, client_address = server_socket.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(client_socket, client_address)
    )

    thread.start()
