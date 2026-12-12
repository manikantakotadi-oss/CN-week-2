
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))

server.listen(5)

print("DNS Server is running...")

while True:
    client, address = server.accept()

    print("Client connected")

    domain = client.recv(1024).decode()

    print("Domain received:", domain)

    try:
        ip = socket.gethostbyname(domain)
    except socket.gaierror:
        ip = "Domain not found"

    client.send(ip.encode())

    client.close()
