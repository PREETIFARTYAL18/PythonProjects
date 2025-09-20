import tkinter as tk
import customtkinter as ctk

from PIL import ImageTk
from authtoken import auth_token

import my_torch_test
from my_torch_test import autocast
from diffusers import StableDiffusionPipeline

# Create the app
app =tk.Tk()
app.geometry("532x622")
app.title("Stable Bud")
ctk.set_appearance_mode("dark")



app.mainloop()