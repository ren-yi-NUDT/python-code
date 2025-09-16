import tkinter as tk
import time
import random

#存活：红色  死亡：白色
stop=False
def randomcell():
    global stop,bricks
    cell1=[[0 for i in range(0,11)] for j in range(0,11)]
    cell2=[[0 for i in range(0,11)] for j in range(0,11)]
    for row in range(1,10):
        for line in range(1,10):
            if random.randint(0,100)<50:
                cell1[row][line]=1
                bricks[row-1][line-1].config(bg='red')
            else:
                cell1[row][line]=0
                bricks[row-1][line-1].config(bg='white')
    while True:
        time.sleep(0.5)
        if stop==True:
            time.sleep(1)
        elif stop==False:
            time.sleep(1)
            for row in range(1,10):
                for line in range(1,10):
                    live=0
                    for i in range(row-1,row+2):
                        for j in range(line-1,line+2):
                            if i==row and j==line:
                                continue
                            elif cell1[i][j]==1:
                                live+=1
                    if cell1[row][line]==1:
                        if (live==2 or live==3):
                            cell2[row][line]=1
                            
                        else:
                            cell2[row][line]=0
                            
                    else:
                        if live==3:
                            cell2[row][line]=1
                            
                        else:
                            cell2[row][line]=0
            for row in range(1,10):
                for line in range(1,10):
                    if cell2[row][line]==1:
                        bricks[row-1][line-1].config(bg='red')
                    else:
                        bricks[row-1][line-1].config(bg='white')                
            cell1=cell2
    
    

def stopgame():
    global stop
    stop=True if stop==False else False


                        




root=tk.Tk()
root.title("生命游戏")



framemain=tk.Frame(root)
framerow=[tk.Frame(framemain) for i in range(9)]
bricks=[[tk.Button(framerow[row],height=1,width=2,state=tk.DISABLED) for row in range(9)] for line in range(9)]
for row in range(9):
    for line in range(9):
        bricks[row][line].pack(side=tk.TOP)
    framerow[row].pack(side=tk.LEFT)
framemain.pack(side=tk.LEFT)

frameside=tk.Frame(root)
start=tk.Button(frameside,text="开始",height=2,width=5,command=randomcell)
stop=tk.Button(frameside,text="停止",height=2,width=5,command=stopgame)
wait=tk.Button(frameside,text="退出",height=2,width=5,command=exit)

label2=tk.Label(frameside,text="点击开始以进行游戏",height=2,width=20)
label3=tk.Label(frameside,text="点击退出以结束游戏",height=2,width=20)
label4=tk.Label(frameside,text="点击暂停以暂停游戏",height=2,width=20)
label5=tk.Label(frameside,text="开始时初始值随机",height=2,width=20)

label2.pack(side=tk.TOP)
label3.pack(side=tk.TOP)
label4.pack(side=tk.TOP)

start.pack(side=tk.TOP)
wait.pack(side=tk.TOP)
stop.pack(side=tk.TOP)
frameside.pack(side=tk.LEFT)


root.mainloop()