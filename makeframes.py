from tkinter import *
from tkinter.ttk import *

screen = Tk()
screen.title(" frames")
screen.geometry("500x400")

top_frame =Frame(screen, borderwidth=3, relief="raised")
top_frame.pack(side=TOP, pady=5)

bottom_frame =Frame(screen,borderwidth=3, relief="raised")
bottom_frame.pack(side=BOTTOM,pady=5)

left_frame =Frame(screen,borderwidth=3, relief="raised")
left_frame.pack(side=LEFT,padx=5)

right_frame =Frame(screen,borderwidth=3, relief="raised")
right_frame.pack(side=RIGHT,padx=5)


Label(top_frame, text="Username").pack()
username =Entry(top_frame,width=25)
username.pack()

Label(top_frame, text="Password:").pack()
password =Entry(top_frame, width=25)
password.pack()


progress_bar = Progressbar(bottom_frame, length=288, mode="determinate")
progress_bar.pack()
while progress_bar['value'] < 100:
        progress_bar['value'] += 1
Button(bottom_frame).pack()
Label(left_frame, text="Items List").pack()
scrool = Scrollbar(left_frame,orient= VERTICAL)
scrool.pack(side = RIGHT, fill= Y)
fruits = Listbox(left_frame, yscrollcommand= scrool.set)
scrool.config(command= fruits.yview )

for i in ["Apple", "Banana", "Orange", "Grapes","Apple", "Banana", "Orange", "Grapes","Apple", "Banana", "Orange", "Grapes"]:
    print(END, i)
    fruits.insert(END,i)
fruits.pack()

Label(right_frame,text="Select Day").pack(pady=3)
day_spin = Spinbox(right_frame,from_=1, to=31, width=5)
day_spin.pack()

Label(right_frame, text="Select Month").pack(pady=3)
month_spin =Spinbox(right_frame,from_=1, to=12, width=5)
month_spin.pack()


screen.mainloop()
