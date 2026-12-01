import socket
from urllib.parse import parse_qs

HOST = "127.0.0.1"
PORT = 5000

grades = {}

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server started: http://{HOST}:{PORT}")


def make_page():
    grades_html = ""

    for subject, marks in grades.items():
        marks_text = ", ".join(map(str, marks))
        grades_html += f"<li>{subject}: {marks_text}</li>"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Grades</title>
    </head>
    <body>
        <h1>Журнал оценок</h1>

        <form method="POST" action="/">
            <label>Дисциплина:</label>
            <input type="text" name="subject" required>

            <br><br>

            <label>Оценка:</label>
            <input type="number" name="grade" min="1" max="5" required>

            <br><br>

            <button type="submit">Добавить</button>
        </form>

        <h2>Оценки</h2>

        <ul>
            {grades_html}
        </ul>
    </body>
    </html>
    """


while True:
    client_socket, client_address = server_socket.accept()

    request = client_socket.recv(4096).decode("utf-8")

    print("\nREQUEST:")
    print(request)

    request_line = request.split("\r\n")[0]

    method, path, version = request_line.split()

    if method == "POST":
        headers, body = request.split("\r\n\r\n", 1)

        data = parse_qs(body)

        subject = data["subject"][0]
        grade = int(data["grade"][0])

        if subject not in grades:
            grades[subject] = []

        grades[subject].append(grade)

        print("Grades:", grades)

    html = make_page()
    html_bytes = html.encode("utf-8")

    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
        f"Content-Length: {len(html_bytes)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("utf-8") + html_bytes

    client_socket.sendall(response)
    client_socket.close()