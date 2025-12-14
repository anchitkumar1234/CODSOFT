import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("400x450")
root.resizable(False, False)

# Title
title_label = tk.Label(root, text="To-Do List", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

# Entry for tasks
task_entry = tk.Entry(root, font=("Arial", 12), width=30)
task_entry.pack(pady=10)

# Listbox to display tasks
task_listbox = tk.Listbox(root, font=("Arial", 12), width=35, height=12)
task_listbox.pack(pady=10)

# Functions
def add_task():
    task = task_entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    try:
        selected_task = task_listbox.curselection()
        task_listbox.delete(selected_task)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete")

def update_task():
    try:
        selected_task = task_listbox.curselection()
        new_task = task_entry.get()
        if new_task == "":
            messagebox.showwarning("Warning", "Please enter updated task")
        else:
            task_listbox.delete(selected_task)
            task_listbox.insert(selected_task, new_task)
            task_entry.delete(0, tk.END)
    except:
        messagebox.showwarning("Warning", "Please select a task to update")

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Task", width=12, command=add_task)
update_button = tk.Button(button_frame, text="Update Task", width=12, command=update_task)
delete_button = tk.Button(button_frame, text="Delete Task", width=12, command=delete_task)

add_button.grid(row=0, column=0, padx=5)
update_button.grid(row=0, column=1, padx=5)
delete_button.grid(row=0, column=2, padx=5)

# Run application
root.mainloop()

