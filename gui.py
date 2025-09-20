import tkinter as tk
from tkinter import scrolledtext
import socket
import threading

class ChatApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat Application")
        self.root.geometry("500x500")

        self.text_area = scrolledtext.ScrolledText(self.root, width=50, height=20)
        self.text_area.pack(padx=10, pady=10)

        self.entry = tk.Entry(self.root, width=40)
        self.entry.pack(padx=10, pady=10)

        self.send_button = tk.Button(self.root, text="Send", command=self.send_message)
        self.send_button.pack(padx=10, pady=10)

        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect(('127.0.0.1', 12345))

        self.receive_thread = threading.Thread(target=self.receive_message)
        self.receive_thread.start()

    def send_message(self):
        message = self.entry.get()
        self.client_socket.send(message.encode())
        self.entry.delete(0, tk.END)

    def receive_message(self):
        while True:
            message = self.client_socket.recv(1024).decode()
            self.text_area.insert(tk.END, f"Server: {message}\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApplication(root)
    root.mainloop()