# -*- coding: cp936 -*-

# 假设'eqs'是一个列表（包含系数和结果），比如：# [[3, -2, 12], 
#  [2,  1,  1]]
def eqsolver(eqs):
    a11, a12, b1 = eqs[0]
    a21, a22, b2 = eqs[1]
    x1, x2 = [0]*2  # 需要初始化，以防分母等于0时直接返回没有定义过的x1, x2
    if (a11*a22-a12*a21) !=0: # 分母不等于0   
        x1 = (b1*a22-a12*b2)/float(a11*a22-a12*a21) # 强制类型转换的目的是：防止传进来的系数都是整数，从而导致整除现象出现
        x2 = (a11*b2-b1*a21)/float(a11*a22-a12*a21)
    return x1, x2

##sample = [[3, -2, 12], [2, 1, 1]]
##x1, x2 = eqsolver(sample)
##print('x1=%.2f'%x1, '  ','x2=%.2f'%x2)

sample = [[1, 2, 3], [2, 4, 8]]
x1, x2 = eqsolver(sample)
print('x1=%.2f'%x1, '  ','x2=%.2f'%x2)
