
import json
import socket
import threading

HOST = "127.0.0.1"
PORT = 8000

messages = []
clients = []

def broadcast():
    response = json.dumps({
        "type": "chat_history",
        "data": messages
    }).encode()

    for client in clients:
        try:
            client.sendall(response)
        except OSError:
            pass

def handle_client(conn, address):
    print(f'Connected from: {address}')
    conn.send(json.dumps({
        "type": "chat_history",
        "data": messages
    }).encode())
    clients.append(conn)
    
    with conn:
        print('Recieving message..')
        
        while True:
            data = conn.recv(1024)
            
            if not data:
                break

            recieved_message = data.decode()
            messages.append(recieved_message)
            broadcast()
            print(f"Chat History: {messages}")
            
    clients.remove(conn)
    print(f"Disconnected: {address}")


with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as server:
    server.bind((HOST, PORT))
    server.listen()
    print(f'Listening server at port {PORT}')

    while True:
        conn, address = server.accept()
        
        thread = threading.Thread(
            target=handle_client,
            args=(conn, address)
        )
        
        thread.start()