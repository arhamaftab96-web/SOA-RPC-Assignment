import socket

HOST = '127.0.0.1'
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("Server is running... Waiting for client.")

conn, addr = server_socket.accept()
print("Connected by", addr)

while True:
    message = conn.recv(1024).decode()
    if not message:
        break
    
    print("Client:", message)
    
    if message == "I am Client":
        reply = "I am Server"
    elif message == "Nice to meet you!":
        reply = "Nice to meet you too!"
    else:
        reply = "Message received"

    conn.send(reply.encode())

conn.close()