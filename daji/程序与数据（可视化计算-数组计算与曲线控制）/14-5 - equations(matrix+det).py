# -*- coding: cp936 -*-
import numpy as np
from numpy.linalg import det

# 假设'eqs'是一个矩阵（包含系数和结果），比如：
# [[3, -2, 12], 
#  [2,  1,  1]]
def eqsolver(eqs):
    x1, x2 = [0]*2  # 需要初始化，以防分母等于0时直接返回没有定义过的x1, x2
    if det(np.hstack((eqs[:,0], eqs[:,1]))) != 0:  # 分母不等于0
        x1 = det(np.hstack((eqs[:,2], eqs[:,1])))/det(np.hstack((eqs[:,0], eqs[:,1])))
        x2 = det(np.hstack((eqs[:,0], eqs[:,2])))/det(np.hstack((eqs[:,0], eqs[:,1])))  
    return x1, x2

sample = np.mat([[3, -2, 12], [2, 1, 1]])
x1, x2 = eqsolver(sample)
print('x1=%.2f'%x1, '  ','x2=%.2f'%x2)
