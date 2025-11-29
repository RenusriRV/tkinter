import tkinter as tk
#import tkinter as tk
from tkinter import *
#from tkinter import ttk #represnt manually
root=tk.Tk()
root.title("Python Tkinter App")
root.geometry("300x300")
label=tk.Label(root,text="Student Application",font=("Arial",100))
label.pack()
but=tk.Button(root,bg="blue",fg="white",text="submit",font=("Arial",20))
but.pack()
root.mainloop()
