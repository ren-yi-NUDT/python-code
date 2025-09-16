import tkinter as tk
from tkinter import messagebox
import time

root=tk.Tk()
root.withdraw()



main_window=tk.Toplevel(root)
main_window.title("游戏开始,请尽全力获得更多雨课堂活跃度")

restime=5
showtimeleft="离下课还有："
showtimeright="秒"
frametop_main=tk.Frame(main_window)
label_left=tk.Label(frametop_main,text=showtimeleft,height=2,width=5)
label_mid=tk.Label(frametop_main,textvariable=restime,height=2,width=3)
label_right=tk.Label(frametop_main,text=showtimeright,height=2,width=2)
label_left.pack(side=tk.LEFT)
label_mid.pack(side=tk.LEFT)
label_right.pack(side=tk.LEFT)
frametop_main.pack(side=tk.TOP)



root=tk.Tk()
root.withdraw()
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
                            bricks[row-1][line-1].config(bg='red')
                        else:
                            cell2[row][line]=0
                            bricks[row-1][line-1].config(bg='white')
                    else:
                        if live==3:
                            cell2[row][line]=1
                            bricks[row-1][line-1].config(bg='red')
                        else:
                            cell2[row][line]=0
                            bricks[row-1][line-1].config(bg='white')
            cell1=cell2