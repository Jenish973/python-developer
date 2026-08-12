# creating button

from tkinter import PhotoImage, Tk, Button


def click():
    print("hello world")


window = Tk()
button = Button(window, text='click me!!')
button.config(command=click)
button.config(font=('ink free', 50, 'bold'))
button.config(bg='green', fg='white')
button.config(activebackground='blue')

button.config(compound='bottom')
button.pack()
window.mainloop()
