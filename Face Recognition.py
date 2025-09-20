import tkinter as tk
from tkinter import filedialog
import face_recognition
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
import os

def load_image():
    # Open a file dialog to select an image
    file_path = filedialog.askopenfilename(
        title="Select Image", filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")]
    )
    if not file_path:
        return

    # Load the image and convert it to RGB
    image = face_recognition.load_image_file(file_path)
    face_locations = face_recognition.face_locations(image)

    # Display the image using matplotlib
    plt.imshow(image)
    ax = plt.gca()

    # Draw rectangles around faces
    for (top, right, bottom, left) in face_locations:
        rect = plt.Rectangle(
            (left, top), right - left, bottom - top, fill=False, color="red", linewidth=2
        )
        ax.add_patch(rect)

    # Display the image with the face detections
    plt.axis("off")
    plt.show()

    # Display the selected image in the Tkinter GUI
    img = Image.open(file_path)
    img.thumbnail((250, 250))  # Resize image for display
    img = ImageTk.PhotoImage(img)
    image_label.config(image=img)
    image_label.image = img

# Initialize the Tkinter window
root = tk.Tk()
root.title("Face Recognition")

# Add a button to load an image
load_button = tk.Button(root, text="Load Image", command=load_image)
load_button.pack(pady=10)

# Label to display the selected image
image_label = tk.Label(root)
image_label.pack()

# Run the Tkinter event loop
root.mainloop()
