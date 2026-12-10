import socket

domain = input("Enter domain: ")
port = int(input("Enter port: "))

ip = socket.gethostbyname(domain)
print(f"IP address: {ip}")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.settimeout(3)
    try:    
        client.connect((ip, port))
        print(f"TCP port {port} is available!")
    except ConnectionRefusedError:
        print(f"TCP port {port} is unavailable!")