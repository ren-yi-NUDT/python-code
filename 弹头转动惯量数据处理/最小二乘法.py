## 最小二乘法求X^2与T^2的关系
## 设X^2与T^2的关系为：X^2=k*T^2+b
import numpy as np

## 原数据录入,平均值已经在表格中计算过
X_ave = np.array([0.05,0.10,0.15,0.20,0.25])
T_ave = np.array([2.0326,2.6161,3.3659,4.1974,5.0778])
m1 = 0.2367
m2 = 0.2363
## 已经化为国际单位

## 最小二乘法计算
X2 = X_ave**2
T2 = T_ave**2
n = len(X2)
sum_x = np.sum(T2)
sum_y = np.sum(X2)
sum_xy = np.sum(T2*X2)
sum_x2 = np.sum(T2**2)
k = (n*sum_xy-sum_x*sum_y)/(n*sum_x2-sum_x**2)
b = (sum_y-k*sum_x)/n
print(f"最小二乘法计算结果：")
print(f"斜率k: {k:.6f}, 截距b: {b:.6f}")
print(f"X^2与T^2的关系为: X^2={k:.6f}*T^2+{b:.6f}")
print(f"由K=k*4Π**2*(m1+m2), 得到K={k:.6f}*4*3.14*(m1+m2)={k*4*np.pi*np.pi*(m1+m2):.6f}")