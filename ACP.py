from tkinter import *
from tkinter import messagebox

class ACP:
    def __init__(self, master):
        self.master = master
        self.master.title("Admin Control Panel")
        self.master.geometry("400x300")
        
        self.label = Label(master, text="Admin Control Panel", font=("Arial", 16))
        self.label.pack(pady=20)
        
        self.add_user_button = Button(master, text="Add User", command=self.add_user)
        self.add_user_button.pack(pady=10)
        
        self.remove_user_button = Button(master, text="Remove User", command=self.remove_user)
        self.remove_user_button.pack(pady=10)
        
        self.view_logs_button = Button(master, text="View Logs", command=self.view_logs)
        self.view_logs_button.pack(pady=10)
        
    def add_user(self):
        messagebox.showinfo("Add User", "Functionality to add a user goes here.")
        
    def remove_user(self):
        messagebox.showinfo("Remove User", "Functionality to remove a user goes here.")
        
    def view_logs(self):
        messagebox.showinfo("View Logs", "Functionality to view logs goes here.")         