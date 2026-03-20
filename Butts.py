import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Butt ons")
window.geometry("600x600")

basicButt = tk.Button(window, text='MamaMia', command=lambda: radical.set('0'))
basicButt.pack()

checking = tk.BooleanVar()
checkers = tk.Checkbutton(window, text="Check it out", command=lambda: print(checking.get()),
                          variable=checking
                          )
checkers.pack()





radical = tk.StringVar()
roundButt = tk.Radiobutton(window, 
                           text='Hellooo',
                           value=1,
                           variable=radical,
                           command=lambda:print(radical.get())
                           )
roundButt.pack()

roundButter = tk.Radiobutton(window, 
                           text='Hell',
                           value=0,
                           variable=radical,
                           )
roundButter.pack()

window.mainloop()