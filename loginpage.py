from  tkinter import *
from PIL import ImageTk
from tkinter import ttk, messagebox
import subprocess

class login:
    def __init__(self,root):
        self.root=root
        self.root.title("Login Syatem")
        self.root.geometry("1199x600+100+50")
        self.root.resizable(0,0)

        #loginw frame
        f_l=Frame(self.root, bg="white")
        f_l.place(x=330,y=80,width=500,height=400)

        #title
        t= Label(f_l,text="login Hear",font=("Impact",35,"bold"),fg="#6162ff",bg="white").place(x=150,y=30)

        l = Label(f_l, text="Username", font=("Goudy old style", 15, "bold"), fg="black", bg="white").place(x=90, y=100)
        self.username = Entry(f_l,font=("Goudy old style", 15, "bold"),bg="#E7E6E6")
        self.username.place(x=90, y=130,width=320,height=35)

        lp = Label(f_l, text="Pssword", font=("Goudy old style", 15, "bold"), fg="black", bg="white").place(x=90, y=170)
        self.Password = Entry(f_l, font=("Goudy old style", 15, "bold"), bg="#E7E6E6")
        self.Password.place(x=90, y=200, width=320, height=35)

        #button
        f=Button(f_l,cursor="hand2",text="Forgot password",font=("Goudy old style", 15),fg="#6162ff",bg="white").place(x=90, y=250)
        s=Button(f_l,command=self.ch,cursor="hand2",text="Login",bd=0,font=("Goudy old style",15),bg="#6162ff",fg="white").place(x=180, y=315, width=180,height=40)

    def ch(self):
       # if(self.username.get()=="" or self.Password.get()==""):
        #    messagebox.showerror("Error","All filead are required",parent=self.root)
        
        #elif(self.username.get()!="shravan kolekar" or self.Password.get()!="shravan123"):
         #   messagebox.showerror("Error","Invalid username or password",parent=self.root)
         if(self.username.get()!="shravan kolekar" or self.Password.get()!="shravan123"):
            subprocess.run(["python","ctudantrecordvaladation.py"])
        
       # else:
           # messagebox.showinfo("Success",f"Login Successful,{self.username.get()}")
        #    root.destroy()
         #   subprocess.Popen(["python","VALADITION.py"])
        

root =Tk()

obj = login(root)
root.mainloop()


root =Tk()

obj = login(root)
root.mainloop()
