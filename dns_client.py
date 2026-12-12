
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

domain = input("Enter website name: ")

client.send(domain.encode())

ip = client.recv(1024).decode()

print("IP Address:", ip)

client.close()
