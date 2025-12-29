import numpy as np
Uh=np.array([20,35,52,67.5,82.5,98.5,114.5,129.5])
B=np.array([5.15,8.75,13,16.9,20.55,24.7,28.45,32.25])

#最小二乘法计算斜率K和截距b
n = len(B)
sum_x = np.sum(B)
sum_y = np.sum(Uh)
sum_xy = np.sum(Uh * B)
sum_x2 = np.sum(B * B)
K = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
b = (sum_y - K * sum_x) / n
print(f"最小二乘法计算结果：")
print(f"斜率K: {K:.4f}")
print(f"截距b: {b:.4f}")    
Rh=K*0.6*1e-3/1
Kh=K/1
print(f"计算得到的霍尔系数为：{Rh*1e3}")
print(f"计算得到的灵敏度为：{Kh*1e3}")