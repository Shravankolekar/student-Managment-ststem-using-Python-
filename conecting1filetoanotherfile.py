import tkinter as tk
import subprocess

def on_login():
    # Here you would add real login validation logic
    if username_entry.get() == "admin" and password_entry.get() == "1234":
        #root.destroy()  # Close the login window
        subprocess.run(["python", "loginpage.py"])  # Launch another script

root = tk.Tk()
root.title("Login")

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

login_button = tk.Button(root, text="Login", command=on_login)
login_button.pack()

root.mainloop()
