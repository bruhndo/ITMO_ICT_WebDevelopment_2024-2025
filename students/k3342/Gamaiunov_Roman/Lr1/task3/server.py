import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"HTTP server started: http://{HOST}:{PORT}")

client_socket, client_address = server_socket.accept()

request = client_socket.recv(1024).decode()

print(f"Request:\n{request}")

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()

response = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/html; charset=utf-8\r\n"
    "\r\n"
    + html
)

client_socket.send(response.encode())

client_socket.close()
server_socket.close()