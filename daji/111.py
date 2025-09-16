import tkinter as tk

root = tk.Tk()
root.title("简洁计算器")

def addnum7(x='7'):
    global text
    text+=x
    return text_var.set(text)
def addnum1(x='1'):
    global text
    text+=x
    return text_var.set(text)
def addnum2(x='2'):
    global text
    text+=x
    return text_var.set(text)
def addnum3(x='3'):
    global text
    text+=x
    return text_var.set(text)
def addnum4(x='4'):
    global text
    text+=x
    return text_var.set(text)
def addnum5(x='5'):
    global text
    text+=x
    return text_var.set(text)
def addnum6(x='6'):
    global text
    text+=x
    return text_var.set(text)
def addnum8(x='8'):
    global text
    text+=x
    return text_var.set(text)
def addnum9(x='9'):
    global text
    text+=x
    return text_var.set(text)
def addnum0(x='0'):
    global text
    text+=x
    return text_var.set(text)
def addsign(x):
    global text
    text+=x
    return text_var.set(text)


def clear():
    global text
    text="0"
    return text_var.set(text)
def delete():
    global text
    text=text[:-1]
    return text_var.set(text)


text_var = tk.StringVar()
text_var.set("0")
text=""
display = tk.Entry(root, width=20, font=('Arial', 16),state="readonly",textvariable=text_var,justify="right")
display.grid(row=0, column=0, columnspan=4)


button = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]
row = 2
col = 0
buttons=[[tk.Button(root, text=button1, width=5, height=2, font=('Arial', 16)) for button1 in button]]
for button0 in buttons:
    button0[col].grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1
clear_button = tk.Button(root, text="C", width=5, height=2, font=('Arial', 16))
clear_button.grid(row=1, column=2)

delete_button = tk.Button(root, text="DE", width=5, height=2, font=('Arial', 16))
delete_button.grid(row=1, column=3)

buttons[0]["command"]=addnum7
buttons[1]["command"]=addnum8
buttons[2]["command"]=addnum9
buttons[4]["command"]=addnum4('4')
buttons[5]["command"]=addnum5('5')
buttons[6]["command"]=addnum6('6')
buttons[8]["command"]=addnum1('1')
buttons[9]["command"]=addnum2('2')
buttons[10]["command"]=addnum3('3')
buttons[12]["command"]=addnum0('0')

buttons[3]["command"]=addsign('/')
buttons[7]["command"]=addsign('*')
buttons[11]["command"]=addsign('-')
buttons[13]["command"]=addsign('+')

clear_button["command"]=clear
delete_button["command"]=delete


root.mainloop()