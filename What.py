import sys
from tkinter import *
from tkinter import ttk

root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid

# Abandon all hope, ye who reads this, dont try t make it work
# if __name__ == "__main__":
#     numeros = len(sys.argv)
#     for i in range(1, numeros):
#         placeholder = sys.argv[i]
#         eeya = ttk.Button(frm, ...)
#         print(eeya.configure())

eeya = ttk.Button(frm)
print(dir(eeya))








