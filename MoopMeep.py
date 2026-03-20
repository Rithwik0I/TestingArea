import tkinter as tk
from tkinter import ttk

def buttsTouched():
    strvar.set("SOUND THE BELLS NOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO")

window = tk.Tk()
window.title('Hellow There')
window.geometry("600x600")

strvar = tk.StringVar()

labubu = tk.Label(window, text='General Kenobi', textvariable=strvar)
labubu.pack()

but = tk.Button(window, text='Alarm', command=buttsTouched)
but.pack()

enter = tk.Entry(window, textvariable=strvar)
enter.pack()

enter2 = tk.Entry(window, textvariable=strvar)
enter2.pack()



window.mainloop()