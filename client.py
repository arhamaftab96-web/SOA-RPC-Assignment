import socket

HOST = '127.0.0.1'
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

messages = ["I am Client", "Nice to meet you!"]

for msg in messages:
    client_socket.send(msg.encode())
    data = client_socket.recv(1024).decode()
    print("Server:", data)

client_socket.close()