import json
import socket
import threading

HOST = "127.0.0.1"
PORT = 8000



def receive_messages(client):
    while True:
        try:
            response = client.recv(4096)

            if not response:
                break

            data = json.loads(response.decode())

            print("\nChat history:", data["data"])

        except (OSError, json.JSONDecodeError):
            break

with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as client:
    client.connect((HOST, PORT))
    print("Client connected!")

    receiver = threading.Thread(
        target=receive_messages,
        args=(client,),
        daemon=True
    )
    receiver.start()
    while True:
        operation_type = input('Send a message to continue, leave it blank to stop: ')
        if operation_type:
            client.sendall(operation_type.encode())
        else:
            empty = ''
            client.sendall(empty.encode())
            break