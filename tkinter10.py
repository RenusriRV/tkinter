#create entry
import tkinter as tk
#import tkinter as tk
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

#from tkinter import ttk #represnt manually
def Response():
    messagebox.showinfo("Status.....!","App Submitted Successfully")
root=tk.Tk()
root.title("Python Tkinter App")
root.geometry("300x300")
label=tk.Label(root,text="Student Application",font=("Arial",25))
label.grid(row=0,column=3,padx=300,pady=10)
rb1=Radiobutton(root,text="MALE",value=1,font=("AArial",14))
rb1.grid(row=2,column=3,padx=100,pady=0)

rb1=Radiobutton(root,text="FEMALE",value=2,font=("AArial",14))
rb1.grid(row=3,column=3,padx=100,pady=0)

but1=tk.Button(root,bg="blue",fg="white",text="Login",font=("Arial",15))
but1.grid(row=1,column=3,padx=300,pady=10)

ent1=tk.Entry(root,width=40,bg="white",fg="black",borderwidth=4)
ent1.grid(row=4,column=3,padx=300,pady=10)

ent2=tk.Entry(root,width=40,bg="white",fg="black",borderwidth=4)
ent2.grid(row=5,column=3,padx=300,pady=10)

#combobox.Combobox(root,text="Languages",width=10)
n=StringVar()
cb1=ttk.Combobox(root,textvariable=n,width=20,height=14)
cb1["values"]=("Python","Numpy","Pandas","Tkinter","Matplot")
cb1.grid(row=6,column=3,padx=300,pady=10)
cb1.current()

but2=tk.Button(root,bg="red",fg="white",text="Submit",font=("Arial",15),command=Response)
but2.grid(row=7,column=3,padx=300,pady=10)

root.mainloop()
