
import socket

HOST = "127.0.0.1"
PORT = 8000

with socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
) as server:
    server.bind((HOST, PORT))

    print(f'[UDP] Listening server at port {PORT}')

    while True:
        data, address = server.recvfrom(1024)
        print(
            f"Message from {address}: "
            f"{data.decode()}"
        )
        server.sendto(
            b"Message received with UPD",
            address
        )