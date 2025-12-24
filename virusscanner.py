from tkinter import Tk, Button
from tkinter import messagebox

root=Tk()
root.title("virus scanner")
root.geometry("200x200")

def msg():
    messagebox.showwarning("alert", "STOP VIRUS FOUND! ")

button=Button(root,text="scan for virus",command=msg)
button.place(x=50,y=80)

root.mainloop()