from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def top_win():

    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")

    label = Label(top, text="This is a top window")
    label.pack()

    top.mainloop()

l = Label(root, text="This is the main window")
btn = Button(root, text="Click here to open Top Window", command=top_win)

l.pack()
btn.pack()

root.mainloop()