import tkinter as tk
#import tkinter as tk
from tkinter import *
#from tkinter import ttk #represnt manually
root=tk.Tk()
root.title("Python Tkinter App")
root.geometry("300x300")
label=tk.Label(root,text="Student Application")
label.pack()
but=tk.Button(root,bg="gray",fg="white",text="submit")
but.pack()
root.mainloop()
