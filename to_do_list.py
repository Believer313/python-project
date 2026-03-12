import tkinter as tk
from tkinter import messagebox

# Add task to the list
def add_task():
    task = task_entry.get()  # Get text from entry box
    if task != "":
        task_list.insert(tk.END, task)  # Add task to listbox
        task_entry.delete(0, tk.END)   # Clear input box
    else:
        messagebox.showwarning("Warning", "Please write a task first!")

# Delete selected task
def delete_task():
    try:
        selected = task_list.curselection()[0]  # Get selected index
        task_list.delete(selected)              # Delete it
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

# Delete all tasks
def clear_all():
    task_list.delete(0, tk.END)  # Delete all items

# Main window
window = tk.Tk()
window.title("Simple To-Do List")
window.geometry("350x400")

# Title text
title_label = tk.Label(window, text="TO-DO LIST", font=("Arial", 16))
title_label.pack(pady=10)

# Listbox for tasks
task_list = tk.Listbox(window, width=40, height=12, font=("Arial", 12))
task_list.pack(pady=10)

# Text entry box
task_entry = tk.Entry(window, width=30, font=("Arial", 12))
task_entry.pack(pady=5)

# Buttons
btn_add = tk.Button(window, text="Add Task", width=15, command=add_task)
btn_add.pack(pady=3)

btn_delete = tk.Button(window, text="Delete Task", width=15, command=delete_task)
btn_delete.pack(pady=3)

btn_clear = tk.Button(window, text="Clear All", width=15, command=clear_all)
btn_clear.pack(pady=3)

# Run app
window.mainloop()
