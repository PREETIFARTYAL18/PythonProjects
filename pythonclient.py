import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat Client")

        self.text_area = scrolledtext.ScrolledText(root, width=50, height=20)
        self.text_area.pack()

        self.entry = tk.Entry(root, width=40)
        self.entry.pack()

        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack()

        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect(("127.0.0.1", 12345))

        threading.Thread(target=self.receive_messages).start()

    def send_message(self):
        message = self.entry.get()
        self.client_socket.send(message.encode())
        self.entry.delete(0, tk.END)

    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode()
                self.text_area.insert(tk.END, f"\n{message}")
            except:
                break

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatClient(root)
    root.mainloop()
