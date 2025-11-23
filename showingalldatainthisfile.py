import tkinter as tk
from tkinter import ttk
import mysql.connector

# MySQL connection setup
def fetch_data():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="shravan",
            database="s1"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM GDMS")
        rows = cursor.fetchall()

        # Clear previous content
        for row in tree.get_children():
            tree.delete(row)

        # Insert new data into the treeview
        for row in rows:
            tree.insert("", tk.END, values=row)

        cursor.close()
        conn.close()
    except Exception as e:
        print("Error:", e)

# GUI setup
root = tk.Tk()
root.title("MySQL Data Viewer")

# Treeview widget to show table data
tree = ttk.Treeview(root, columns=(1, 2, 3, 4, 5, 6, 7, 8), show="headings", height=30)
tree.pack()

tree.heading(1, text="ID")
tree.heading(2, text="Name")
tree.heading(3, text="Collage Name")
tree.heading(4, text="Class")
tree.heading(5, text="Playing In")
tree.heading(6, text="Year")
tree.heading(7, text="Book Name")
tree.heading(8, text="Date")



# Button to fetch data
btn = tk.Button(root, text="Load Data", command=fetch_data)
btn.pack(pady=10)

root.mainloop()
