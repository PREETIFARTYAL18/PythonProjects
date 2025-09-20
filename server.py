import socket
import threading

clients = {}
usernames = {}

def handle_client(client_socket, client_address):
    username = client_socket.recv(1024).decode("utf-8")  # Get username
    usernames[username] = client_socket  # Store client connection
    print(f"User {username} connected from {client_address}")
    
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")
            if message:
                broadcast_message(message, client_socket, username)
            else:
                break
        except:
            break

    del usernames[username]
    clients.remove(client_socket)
    client_socket.close()

def broadcast_message(message, client_socket, username):
    for client in clients:
        if client != client_socket:
            try:
                client.send(f"{username}: {message}".encode("utf-8"))
            except:
                clients.remove(client)

# Setting up the server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 5555))
server.listen(5)
print("Server is running... Waiting for clients.")

while True:
    client_socket, client_address = server.accept()
    username = client_socket.recv(1024).decode("utf-8")
    clients.append(client_socket)
    
    thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
    thread.start()
