import tkinter as tk
from tkinter import messagebox
import random
import string

# ---------------- BACKEND LOGIC ----------------
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid positive number")
        return

    characters = string.ascii_letters

    if numbers_var.get():
        characters += string.digits
    if symbols_var.get():
        characters += string.punctuation

    password = ""
    for _ in range(length):
        password += random.choice(characters)

    result_label.config(text=password)

# ---------------- FRONTEND (GUI) ----------------
window = tk.Tk()
window.title("Password Generator")
window.geometry("400x320")
window.resizable(False, False)

# Title
tk.Label(
    window,
    text="Password Generator",
    font=("Arial", 18, "bold")
).pack(pady=10)

# Password length
tk.Label(window, text="Enter Password Length:").pack()
length_entry = tk.Entry(window, width=20)
length_entry.pack(pady=5)

# Options
numbers_var = tk.BooleanVar()
symbols_var = tk.BooleanVar()

tk.Checkbutton(
    window,
    text="Include Numbers (0-9)",
    variable=numbers_var
).pack()

tk.Checkbutton(
    window,
    text="Include Symbols (!@#$)",
    variable=symbols_var
).pack()

# Generate button
tk.Button(
    window,
    text="Generate Password",
    command=generate_password,
    width=20,
    bg="#4CAF50",
    fg="white"
).pack(pady=15)

# Output
tk.Label(window, text="Generated Password:").pack()
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    fg="blue",
    wraplength=350
)
result_label.pack(pady=5)

# Run the application
window.mainloop()
