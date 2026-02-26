import socket


def main():
    server_socket = socket.create_server(("localhost", 8080), reuse_port=True)

    while True:
        connection, address = server_socket.accept()
        request = connection.recv(4096).decode()

        target = request.split("\n")[0].split()[1]
        if target == "/":
            target = "/index.html"

        try:
            file = open(f"html_files{target}")
            content = file.read()
            file.close()
            response = f"HTTP/1.0 200 OK\n\n{content}"
            connection.sendall(response.encode())
        except:
            response = f"HTTP/1.0 404 Not Found\n\n"
            connection.sendall(response.encode())

        connection.close()


if __name__ == "__main__":
    main()
