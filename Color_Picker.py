from tkinter import *
from tkinter import colorchooser

win = Tk()

w = 250
h = 250
sw = win.winfo_screenwidth()
sh = win.winfo_screenheight()
x = (sw/2)-(w/2)
y = (sh/2)-(h/2)

topwindow=[]

def colorchoose():
    col = colorchooser.askcolor()[1]
    top = Toplevel()
    top.geometry("100x100")
    topwindow.append(top)
    top.config(bg=col)
    win.config(bg=col)
    lbl.config(text=col)
    top.mainloop()
    
def close():
    for i in range(len(topwindow)):
        top=topwindow[i]
        top.destroy()

lbl = Label(win,text="")
lbl.pack()

btnchoose = Button(win,text="Color Picker",fg="white",bg="green",activebackground="red",
             activeforeground="black",font=("times",15,"bold"),command=colorchoose)
btnchoose.pack(pady=20)

btnclose = Button(win,text="Close",fg="black",bg="red",activebackground="red",
             activeforeground="black",font=("times",15,"bold"),command=close)
btnclose.pack(pady=20)

win.geometry("%dx%d+%d+%d"%(w,h,x,y))
win.mainloop()