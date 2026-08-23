#creating a menu bar 
import tkinter
from tkinter import *



win = Tk()

def nothing():
    file = Toplevel(win)
    button = Button(file , text='do nothing')
    button.pack()
#adding menubar in window
menubar = Menu(win)

#adding options in menu bar
filemenu = Menu(menubar)
filemenu.add_command(label='New window' ,command=nothing)
filemenu.add_command(label='New File' ,command=nothing)
filemenu.add_command(label='Open' ,command=nothing)
filemenu.add_command(label='Close' ,command=nothing)
filemenu.add_separator()
filemenu.add_command(label='Save' ,command=nothing)
filemenu.add_command(label='Save as' ,command=nothing)
filemenu.add_separator()
filemenu.add_command(label='Pugger' ,command=nothing)
filemenu.add_command(label='Close tab' ,command=nothing)
filemenu.add_separator()
filemenu.add_command(label='Exit' ,command=win.quit)

#additional step to attach options to menubar 
menubar.add_cascade(label='File',menu = filemenu)



editmenu = Menu(menubar)




win.config(menu=menubar)

win.mainloop()