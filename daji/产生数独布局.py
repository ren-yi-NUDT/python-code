import numpy as np
layout=np.array([[0 for _ in range(9)] for _ in range(9)])
#np.zeros((9,9))

def checkline(line,idx):
    for row in range(0,idx):
        if layout[line,row] and layout[line,row]==layout[line,idx]:
            return False
    for row in range(idx,9):
        if layout[line,row] and layout[line,row]==layout[line,idx]:
            return False
    return True

def checkrow(idx,row):
    for line in range(0,idx):
        if layout[line,row] and layout[line,row]==layout[idx,row]:
            return False
    for line in range(idx,9):
        if layout[line,row] and layout[line,row]==layout[idx,row]:
            return False
    return True
        

def checkblock(line,row):
    bline=(line+1)//3
    brow=(row+1)//3
    for c in range(bline*3,bline*3+3):
        for r in range(brow*3,brow*3+3):
            if c!=line and r!=row and layout[line,row] and layout[c,r]==layout[line,row]:
                return False
    return True
    
def check(line,row):
    if checkblock(line,row) and checkline(line,row) and checkrow(line,row):
        return True
    return False



def out():
    for i in layout:
        for j in i:
            print(j,end=" ")
        print(" ")


def dfs(line,row):
    if line==8 and row==8:
        out()
        return True
    else:
        global layout
        for num in range(1,10):
            layout[line,row]=num
            if check(line,row):
                if row<8:
                    dfs(line,row+1)
                else:
                    dfs(line+1,0)
                layout[line,row]=0
                continue
        return False
                
    
        

        
        

dfs(0,0)       