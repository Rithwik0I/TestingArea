import tkinter as tk
# from tkinter import ttk
import ttkbootstrap as ttk



def calculate():
    cels = celsius.get()
    kelvOut.set(cels+273)
    fahOut.set((cels*9/5)+32)


window = ttk.Window(themename="darkly")
window.title("Temperatures")
window.geometry('500x250')

litto = tk.BooleanVar()


titleLabel = ttk.Label(window, text="Convert Celsius to other temperatures", font="Arial 14 bold")
titleLabel.pack()

# Celsius Input Frame
celsFrame = ttk.Frame(window)

celsius = tk.IntVar()
celsEntry = ttk.Entry(celsFrame, textvariable = celsius)
celsSubmit = ttk.Button(celsFrame, text='Convert', command=calculate)

celsEntry.pack(side='left', padx=10)
celsSubmit.pack(side='left')
celsFrame.pack(pady=15)

#Kelvin Output Frame
kelvFrame = ttk.Frame(window)
kelvOut = tk.StringVar()
kelvTitle = ttk.Label(kelvFrame, text="In Kelvins : ", font='Arial 10')
kelvins = ttk.Label(kelvFrame, text='Kelvins', font='Arial 10 bold', textvariable=kelvOut)

kelvTitle.pack(side='left', padx=10)
kelvins.pack(side='left')
kelvFrame.pack(pady=15)

#Fahrenheit Output Frame
fahFrame = ttk.Frame(window)
fahOut = tk.StringVar()
fahTitle = ttk.Label(fahFrame, text='In Fahrenheit : ', font='Arial 10')
fahren = ttk.Label(fahFrame, textvariable=fahOut, font='Arial 10 bold')

fahTitle.pack(side='left', padx=10)
fahren.pack(side='left')
fahFrame.pack(pady=15)






window.mainloop()