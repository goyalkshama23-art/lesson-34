from tkinter import *
from tkinter import messagebox
root = Tk()
root.title('Activity 2')
root.geometry('200x200')
def msg():
    messagebox.showwarning('Alert', 'Stop! Virus detected')
button = Button(root, text= 'Check for virus', command=msg)
button.place(x=40,y=80)
root.mainloop()