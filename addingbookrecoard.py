import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def on_select(event):
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    e4.delate(0, tk.END)
    
    selected = listBox.focus()
    values = listBox.item(selected, 'values')
    
    if values:
        e1.insert(0, values[0])
        e2.insert(0, values[1])
        e3.insert(0, values[2])
        e4.insert(0, values[3])

def add():
    name = e2.get().strip()
    bookname = e3.get().strip()
    date=e4.get().strip()
    

    if  not name or not bookname or not date:
        messagebox.showwarning("Error", "All fields are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "INSERT INTO bookrecoard1 (name, bookname, date) VALUES ( %s, %s, %s)"
        val = (name, bookname, date)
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
    bookname = e3.get().strip()
    date=e4.get().strip()

    if not id or not name or not bookname or not date:
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    try:
        sql = "UPDATE bookrecoard1 SET name=%s, bookname=%s, date=%s WHERE id=%s"
        val = (name, bookname,date, id)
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
        sql = "DELETE FROM bookrecoard1 WHERE id=%s"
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
    e4.delete(0, tk.END)

def show():
    for row in listBox.get_children():
        listBox.delete(row)

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    mc.execute("SELECT id,name,bookname,date FROM bookrecoard1")
    records = mc.fetchall()
    for record in records:
        listBox.insert("", tk.END, values=record)
    m.close()

def search():
    """id = e1.get().strip()
   
    if not id :
        messagebox.showwarning("Error", "All fields are required!")
        return

    m = mysql.connector.connect(host="localhost", user="root", password="shravan", database="s1")
    mc = m.cursor()
    mc.execute("select * from bookrecoard whare id=%s")
    records = mc.fetchall()
    for record in records:
        listBox.insert("", tk.END, values=record)
    m.close()"""
    id = e1.get()
    if id in add():
        record = records[id]
        label_result.config(text=f"Name: {record['name']}, bookname: {record['bookname']}, date: {record['date']}")
    else:
        messagebox.showerror("Error", "ID not found!")



# GUI setup
root = tk.Tk()
root.geometry("1000x500")
root.title("Student Registration")

tk.Label(root, text="ID").place(x=400, y=10)
tk.Label(root, text="Name").place(x=400, y=40)
tk.Label(root, text="Book Name").place(x=400, y=80)
tk.Label(root, text="Date").place(x=400, y=120)

e1 = tk.Entry(root)
e1.place(x=500, y=10)

e2 = tk.Entry(root)
e2.place(x=500, y=40)

e3 = tk.Entry(root)
e3.place(x=500, y=80)

e4 = tk.Entry(root)
e4.place(x=500, y=120)

tk.Button(root, text="Add", command=add, height=2, width=13).place(x=300, y=150)
tk.Button(root, text="Update", command=update, height=2, width=13).place(x=430, y=150)
tk.Button(root, text="Delete", command=delete, height=2, width=13).place(x=560, y=150)
tk.Button(root, text="search", command=search, height=2, width=13).place(x=690, y=150)       


cols = ("id", "name", "bookname","date")
listBox = ttk.Treeview(root, columns=cols, show="headings")

for col in cols:
    listBox.heading(col, text=col)
    listBox.column(col, width=200, anchor="center")

listBox.place(x=100,y =250, width=830, height=200)
listBox.bind('<Double-Button-1>', on_select)

show()
root.mainloop()
