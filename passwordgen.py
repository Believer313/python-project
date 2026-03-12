import tkinter as tk
import string
import random
from tkinter import messagebox

# Function to generate random password
def generate_password():
    length = entry_length.get()

    # Check if nothing entered
    if length == "":
        messagebox.showwarning("Warning", "Please enter password length!")
        return
    
    # Convert to number
    length = int(length)

    # Characters used in password
    letters = string.ascii_letters       # A–Z, a–z
    numbers = string.digits              # 0–9
    symbols = string.punctuation         # !@#$%^&*

    all_characters = letters + numbers + symbols

    password = "".join(random.choice(all_characters) for _ in range(length))

    output_password.set(password)

# Main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("350x300")

# Title
label_title = tk.Label(root, text="PASSWORD GENERATOR", font=("Arial", 16, "bold"))
label_title.pack(pady=10)

# Password length input
label_length = tk.Label(root, text="Enter password length:", font=("Arial", 12))
label_length.pack()

entry_length = tk.Entry(root, width=10, font=("Arial", 12))
entry_length.pack(pady=5)

# Generate button
btn_generate = tk.Button(root, text="Generate Password", width=20, command=generate_password)
btn_generate.pack(pady=10)

# Output field
output_password = tk.StringVar()

label_output = tk.Label(root, text="Generated Password:", font=("Arial", 12))
label_output.pack()

output_box = tk.Entry(root, textvariable=output_password, width=30, font=("Arial", 12))
output_box.pack(pady=5)

# Run the window
root.mainloop()
