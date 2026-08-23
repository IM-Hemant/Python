#Windows configuration widget
import tkinter
from tkinter import *

win = Tk()
frame = Frame(win)
frame.pack()

frame2 = Frame(win)
frame2.pack()

rb = Button(frame,text ='Red', fg='red')
rb.pack(side=LEFT)

bb = Button(frame,text='Blue',fg='blue')
bb.pack(side=LEFT)

cc = Button(frame,text='Black',fg='black')
cc.pack(side=LEFT)

gb = Button(frame2 ,text='Green',fg='green')
gb .pack(side=BOTTOM)


win.mainloop()