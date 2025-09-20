import random
import string
import tkinter as tk
from tkinter import messagebox

# Functions used to generate random passwords
def generate_password(length):
    all_characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(all_characters) for _ in range(length))
    return password

# Function used to generate password length
def update_password():
    length_str = length_entry.get()
    if not length_str.isdigit():
        messagebox.showerror("Error", "Entered length must be an integer.")
        return
    
    length = int(length_str)
    
    if length < 8:
        strength_label.config(text="Your password is weak", fg="red")
    else:
        strength_label.config(text="Your password is strong", fg="green")
    
    password = generate_password(length)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# copy_to_clipboard function
def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    root.update()
    
    messagebox.showinfo("Copied", "Your password is copied to clipboard.")

# Renew password function
def renew_password():
    if length_entry.get().isdigit():
        update_password()
    else:
        messagebox.showerror("Error", "Please enter a valid password length first.")

# main GUI 
root = tk.Tk()
root.title("Random Password Generator")

# Key points that have to follow during random password generator
key_points = [
    "1. Length should be at least of 8 characters.",
    "2. Include both uppercase and lowercase letters.",
    "3. Include numbers.",
    "4. Include special characters.",
]

for idx, point in enumerate(key_points):
    tk.Label(root, text=point).grid(row=idx, column=0, columnspan=3, padx=5, pady=5)

# Enter password length here
tk.Label(root, text="Entered password length must be of 8 or longer:").grid(row=len(key_points), column=0, columnspan=2, padx=5, pady=5)
length_entry = tk.Entry(root)
length_entry.grid(row=len(key_points), column=2, padx=5, pady=5)

# generate button
generate_button = tk.Button(root, text="Generate Your Random Password Here", command=update_password)
generate_button.grid(row=len(key_points) + 1, column=0, columnspan=3, padx=5, pady=5)

# Your generated password displayed here
password_entry = tk.Entry(root, width=40)
password_entry.grid(row=len(key_points) + 2, column=0, columnspan=3, padx=5, pady=5)

# Renew button
renew_button = tk.Button(root, text="Renew Your Password", command=renew_password)
renew_button.grid(row=len(key_points) + 3, column=0, padx=5, pady=5)

# copy_to_clipboard option button
copy_button = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard)
copy_button.grid(row=len(key_points) + 3, column=1, columnspan=2, padx=5, pady=5)

# Here length of the password is displayed
strength_label = tk.Label(root, text="")
strength_label.grid(row=len(key_points) + 4, column=0, columnspan=3, padx=5, pady=5)

root.mainloop()