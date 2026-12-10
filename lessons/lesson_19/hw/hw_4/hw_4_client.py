import socket

HOST = "127.0.0.1"
PORT = 8000

with socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
) as client:
    client.connect((HOST, PORT))
    message = "Hello from Python Client UDP"
    client.sendall(message.encode())
    response = client.recv(1024)
    print("Server response:", response.decode())