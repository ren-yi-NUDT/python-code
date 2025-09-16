import tkinter as tk
def numberclick(selectionbutton):
    for each in selections:
        each['relief']=tk.RAISED
    selectionbutton['relief']=tk.SOLID

def gridclick(row,column):
    for number in range(1,10):
        if selections[number-1]['relief']==tk.SOLID:
            gridvar[row][column].set(number)
            selections[number-1]['relief']=tk.RAISED
            break
    
            
root=tk.Tk()
root.title("数独游戏")


frametop=tk.Frame(root)
gridvar= [[tk.StringVar() for column in range(9)] for row in range(9)]
frame_row=[tk.Frame(frametop) for i in range(9)]
grid=[[tk.Button(frame_row[column],relief=tk.GROOVE,width=3,height=1 ,textvariable=gridvar[row][column],
        command=lambda c=column,r=row: gridclick(r,c)) for column in range(9)] for row in range(9)]
for row in range(9):
    for column in range(9):
        grid[row][column].pack(side=tk.LEFT)
    frame_row[row].pack(side=tk.TOP)
frametop.pack(side=tk.TOP,pady=10)


framemiddle=tk.Frame(root)
selections=[tk.Button(framemiddle,width=3,text="%d"%num,relief=tk.RAISED ,font=('Helvetica','12'),
        command= lambda n=num:numberclick(selections[n-1])) for num in range(1,10)]
for items in selections:
    items.pack(side=tk.LEFT)
framemiddle.pack(side=tk.TOP,pady=15)


framebottom = tk.Frame(root)
erase = tk.Button(framebottom, text="删除", relief = tk.RAISED, font =
             ('HeiTi', '14', 'bold'), width=7, height=1, bg='darkgreen', fg='white')
erase.pack(side=tk.LEFT, padx=15)
check = tk.Button(framebottom, text="核查", relief = tk.RAISED, font = 
              ('HeiTi', '14', 'bold'), width=7, height=1, bg='darkblue', fg='white')
check.pack(side=tk.LEFT, padx=15)
ok = tk.Button(framebottom, text="退出", relief = tk.RAISED, command=
   exit, font = ('HeiTi', '14', 'bold'), width=7, height=1, bg='brown', fg='white')
ok.pack(side=tk.LEFT, padx=15)
framebottom.pack(side=tk.TOP, pady=5)



root.mainloop()

#已实现通过浮雕效果的变换传递信息
#下一步任务是做到给定数独初始值，以及判断作答是否正确
