import tkinter 
from tkinter import *
from tkinter import messagebox
def Ok():
    uname=e1.get()
    password=e2.get()
    if(uname=="" and password==""):
        messagebox.showinfo("Credentials","Blank Not allowed")
    elif(uname=="Admin" and password=="123"):
        messagebox.showinfo("Credentials","Login Success")
        root.destroy()
    else:
        messagebox.showinfo("", "Incorrect Username and password")
root=tkinter.Tk()
root.title("Login")
root.geometry("300x200")
global e1
global e2
Label(root,text="Username").place(x=10,y=10)
Label(root,text="Password").place(x=10,y=40)
e1=Entry(root)
e1.place(x=140,y=10)
e2=Entry(root)
e2.place(x=140,y=40)
e2.config(show="*")
Button(root,text="Login",command=Ok, height=3,width=13).place(x=10,y=100)
root.mainloop()