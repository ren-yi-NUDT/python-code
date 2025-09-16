# -*- coding: cp936 -*-
import numpy as np
from numpy.linalg import det

# 假设'eqs'是一个未知阶数的矩阵（包含系数和结果）
def eqsolver(eqs):
    M, N = np.shape(eqs)       # M个方程、N-1个未知量（最后一列是结果）
    x = [0.0]*(N-1)                   # N-1个未知量，初始值均为0
    D  = np.mat(eqs[:, :-1])    # 根据输入矩阵构建分母矩阵（去除结果列即可）
    if det(D) != 0:                    # 分母矩阵的行列式不等于0
        for i in range(N-1):
            Di = D.copy()             # 需要拷贝一份数据，直接使用Di=D，则两者只会是共用一块空间
            Di[:, i] = eqs[:, -1]     # 将最后一列的结果列替换第i列
            x[i] = det(Di)/det(D)
    return x

sample = np.mat([[2, -1, -1,  1, 2],
                 [1,  1, -2,  1, 4], 
                 [4, -6,  2, -2, 4],
                 [3,  6, -8,  7, 9]])

print('\n输入矩阵:\n', sample, '\n')
x = eqsolver(sample)
print('根计算结果: ', x, '\n')
print('根计算结果格式化输出: ', ['%.2f, '%e for e in x], '\n')
