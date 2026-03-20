import tkinter as tk
from tkinter import ttk



def buttonFunc():
    hol = enter.get()
    print(hol)
    label['text']=hol
    enter['state']='disabled'
    butts['state']='disabled'

def runItBack():
    label['text']='HeeHoo'
    enter['state']='enabled'
    butts['state']='enabled'

window = tk.Tk()
window.title('Hi there')

label = ttk.Label(window, text='HeeHoo')
label.pack()
enter = ttk.Entry(window)
enter.pack()
butts = ttk.Button(window, text='Blargh', command= buttonFunc)
butts.pack()
runItBackton = ttk.Button(window, text='Reset', command=runItBack)
runItBackton.pack()

window.mainloop()   