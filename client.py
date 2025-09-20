import socket
import tkinter as tk
from tkinter import scrolledtext, simpledialog
from threading import Thread

# Function to receive messages from the server
def receive_message(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")
            if message:
                chat_window.config(state=tk.NORMAL)
                chat_window.insert(tk.END, message + "\n")
                chat_window.config(state=tk.DISABLED)
        except:
            break

# Function to send messages to the server
def send_message():
    message = entry_box.get()
    if message.strip():
        client_socket.send(message.encode("utf-8"))
        chat_window.config(state=tk.NORMAL)
        chat_window.insert(tk.END, "You: " + message + "\n")
        chat_window.config(state=tk.DISABLED)
        entry_box.delete(0, tk.END)

# Function to set up username
def set_username():
    username = simpledialog.askstring("Input", "Enter your username:")
    client_socket.send(username.encode("utf-8"))
    return username

# Function to invite friend
def invite_friend():
    friend_username = simpledialog.askstring("Input", "Enter your friend's username:")
    # Send invite (just a placeholder for now)
    client_socket.send(f"Invite: {friend_username}".encode("utf-8"))

# Setting up the client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 5555))

# Set up username
username = set_username()

# Creating the GUI for chat
root = tk.Tk()
root.title("Chat Application")
root.geometry("400x500")

# Invite friend button
invite_button = tk.Button(root, text="Invite Friend", command=invite_friend)
invite_button.pack(pady=5)

chat_window = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry_box = tk.Entry(root, font=("Arial", 12))
entry_box.pack(padx=10, pady=5, fill=tk.X)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(pady=5)

# Start receiving messages in a separate thread
receive_thread = Thread(target=receive_message, args=(client_socket,))
receive_thread.start()

root.mainloop()
