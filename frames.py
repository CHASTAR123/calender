from tkinter import *
from tkinter.ttk import *

screen = Tk()

screen.title('basics')
screen.geometry('500x500', )
screen.config(background='red')

frame1 = Frame(screen, relief= 'raised',border= 5, borderwidth= 5, width= 300)
frame1.pack(pady= 20)

frame2 = Frame(screen, relief= 'raised',border= 5, borderwidth= 5, width= 300)
frame2.pack(pady= 20, side= RIGHT)
def go():
    print('hello')
    button.config(default= 'disabled')
    
    while progress_bar['value'] < 100:
        progress_bar['value'] += 0.1


progress_bar = Progressbar(frame1, length= 200, mode='determinate',orient= VERTICAL, cursor= "hand1")


progress_bar.pack(side= 'left', anchor= 'nw')
def go():
    print('hello')
    while progress_bar['value'] < 100:
        progress_bar['value'] += 1

button = Button(frame1,text = 'go', name= 'gobutton', command= go)
button.pack(side= 'left', anchor = 'sw')
L = Listbox(frame2, width= 10, height= 5)

for i in range(10):
    L.insert(i,'icey')
L.pack()


screen.mainloop()