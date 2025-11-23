import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def on_select(event):
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    
    selected = listBox.focus()
    values = listBox.item(selected, 'values')
    
    if values:
        e1.insert(0, values[0])
        e2.insert(0, values[1])
        e3.insert(0, values[2])

def add():
    id = e1.get().strip()
    name = e2.get().strip()
    collagename = e3.get().strip()

    if  not name or not collagename:
        messagebox.showwarning("Error", "name and collage name are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "INSERT INTO studant12 (name, collagename) VALUES ( %s, %s)"
        val = ( name, collagename)
        mc.execute(sql, val)
        m.commit()
        messagebox.showinfo("Information", "Record inserted successfully")
        clear_fields()
        show()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        m.rollback()
    finally:
        m.close()

def update():
    id = e1.get().strip()
    name = e2.get().strip()
    collagename = e3.get().strip()

    if not id or not name or not collagename:
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "UPDATE studant12 SET name=%s, collagename=%s WHERE id=%s"
        val = (name, collagename, id)
        mc.execute(sql, val)
        m.commit()
        messagebox.showinfo("Information", "Record updated successfully")
        clear_fields()
        show()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        m.rollback()
    finally:
        m.close()

def delete():
    id = e1.get().strip()

    if not id:
        messagebox.showwarning("Input Error", "ID field is required to delete!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "DELETE FROM studant12 WHERE id=%s"
        val = (id,)
        mc.execute(sql, val)
        m.commit()
        messagebox.showinfo("Information", "Record deleted successfully")
        clear_fields()
        show()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        m.rollback()
    finally:
        m.close()

def clear_fields():
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)

def show():
    for row in listBox.get_children():
        listBox.delete(row)

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    mc.execute("SELECT id, name, collagename FROM studant12")
    records = mc.fetchall()
    for record in records:
        listBox.insert("", tk.END, values=record)
    m.close()

"""def show():
    id = e1.get().strip()
   
    if not id :
        messagebox.showwarning("Error", "All fields are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "select * from shravan where id=%s"
        val = (id)
        mc.execute(sql, val)
        m.commit()
        messagebox.showinfo("Information", "Record inserted successfully")
        clear_fields()
        show()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        m.rollback()
    finally:
        m.close()"""



# GUI setup
root = tk.Tk()
root.geometry("800x500")
root.title("Student Registration")

tk.Label(root, text="ID").place(x=300, y=10)
tk.Label(root, text="Name").place(x=300, y=50)
tk.Label(root, text="College Name").place(x=300, y=100)

e1 = tk.Entry(root)
e1.place(x=400, y=10)

e2 = tk.Entry(root)
e2.place(x=400, y=50)

e3 = tk.Entry(root)
e3.place(x=400, y=100)

tk.Button(root, text="Add", command=add, height=2, width=13).place(x=300, y=150)
tk.Button(root, text="Update", command=update, height=2, width=13).place(x=430, y=150)
tk.Button(root, text="Delete", command=delete, height=2, width=13).place(x=560, y=150)
#tk.Button(root, text="show", command=show, height=2, width=13).place(x=630, y=150)       


cols = ("id", "name", "collagename")
listBox = ttk.Treeview(root, columns=cols, show="headings")

for col in cols:
    listBox.heading(col, text=col)
    listBox.column(col, width=200, anchor="center")

listBox.place(x=100, y=250, width=640, height=200)
listBox.bind('<Double-Button-1>', on_select)

show()
root.mainloop()
