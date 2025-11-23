import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def on_select(event):
    e1.delete(0, tk.END)
def clear_fields():
    e1.delete(0, tk.END)
    
def show():
    for row in listBox.get_children():
        listBox.delete(row)

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    mc.execute("SELECT id,name,collagename,bookname,date FROM studantbook")
    records = mc.fetchall()
    for record in records:
        listBox.insert("", tk.END, values=record)
    m.close()
    show()



# GUI setup
root = tk.Tk()
root.geometry("1500x1000")
root.title("Student Registration")

#tk.Label(root, text="ID").place(x=650, y=50)

"""e1 = tk.Entry(root)
e1.place(x=750, y=50)
tk.Button(root, text="search", command=show, height=2, width=13).place(x=940, y=250)       
"""

cols = ("id", "name","collagename", "bookname","date")
listBox = ttk.Treeview(root, columns=cols, show="headings")

for col in cols:
    listBox.heading(col, text=col)
    listBox.column(col, width=200, anchor="center")

listBox.place(x=300,y =100, width=1000, height=500)
listBox.bind('<Double-Button-1>', on_select)

show()
root.mainloop()
