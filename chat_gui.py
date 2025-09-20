import tkinter as tk
from tkinter import scrolledtext
from chatbot import get_bot_response  # Importing bot response function

# Function to send message and get bot response
def send_message():
    user_input = entry_box.get()
    if user_input.strip():
        chat_window.config(state=tk.NORMAL)
        chat_window.insert(tk.END, "You: " + user_input + "\n")
        chat_window.config(state=tk.DISABLED)

        # Get bot response
        bot_response = get_bot_response(user_input)
        chat_window.config(state=tk.NORMAL)
        chat_window.insert(tk.END, "Bot: " + bot_response + "\n")
        chat_window.config(state=tk.DISABLED)

        entry_box.delete(0, tk.END)  # Clear entry box

# Creating the main chat window
root = tk.Tk()
root.title("Chat Application")
root.geometry("800x800")

# Chat display area
chat_window = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Entry box for user input
entry_box = tk.Entry(root, font=("Arial", 12))
entry_box.pack(padx=10, pady=5, fill=tk.X)

# Send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(pady=5)

root.mainloop()
