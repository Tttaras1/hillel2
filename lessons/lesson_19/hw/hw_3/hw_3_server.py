
import socket

HOST = "127.0.0.1"
PORT = 8000

with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as server:
    server.bind((HOST, PORT))
    server.listen()
    print(f'Listening server at port {PORT}')

    conn, address = server.accept()

    with conn:
        print(f'Connected from: {address}')
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print("Received:", data.decode())
            conn.sendall(data)