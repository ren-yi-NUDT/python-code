import tkinter as tk
import numpy as np
from sympy import DotProduct
root=tk.Tk()
root.title("计算器")


text_var = tk.StringVar()
text_var.set("0")
display = tk.Entry(root, width=20, font=('Arial', 16),state="readonly",textvariable=text_var,justify="right")
display.grid(row=0, column=0, columnspan=4)

framebottom=tk.Frame(root)
framerow0=tk.Frame(framebottom)
framerow1=tk.Frame(framebottom)
framerow2=tk.Frame(framebottom)
framerow3=tk.Frame(framebottom)

plus=tk.Button(framerow3,height=3,width=3,text='+')
minus=tk.Button(framerow3,height=3,width=3,text='-')
multiply=tk.Button(framerow3,height=3,width=3,text='X')
division=tk.Button(framerow3,height=3,width=3,text='/')
plus.pack(side=tk.TOP)
minus.pack(side=tk.TOP)
multiply.pack(side=tk.TOP)
division.pack(side=tk.TOP)
framerow0.pack(side=tk.LEFT)



dot=tk.Button(framerow2,height=3,width=3,text='.')




    





framebottom.grid(row=0, column=0, columnspan=4)
tk.mainloop()
