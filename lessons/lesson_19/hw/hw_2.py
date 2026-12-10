import socket

domain_name = input('Enter domain name yyou would like to resolve: ')

try:
    data = socket.gethostbyname(domain_name)

    print(f"Domain address for {domain_name} is: {data}")
except Exception:
    print("Couldn't resolve address for a given domain name!")