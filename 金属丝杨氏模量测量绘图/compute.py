import numpy as np
delta_n=4.1875*pow(10,-3)
F=4.9
L=0.796
D=0.8295
d=3.853*pow(10,-4)
K=7.75*pow(10,-2)
E=8*F*L*D/(np.pi*d*d*K*delta_n)
print(E)
# 最小二乘法
m_list=[1.5,2,2.5,3,3.5,4,4.5,5]
delta_n_list=[4.25*pow(10,-3),5*pow(10,-3),4*pow(10,-3),4*pow(10,-3),4.25*pow(10,-3),4*pow(10,-3),4*pow(10,-3),4*pow(10,-3)]

# 转换为numpy数组以便计算
m = np.array(m_list)
delta_n = np.array(delta_n_list)

# 计算最小二乘法的斜率和截距
n = len(m)
sum_x = np.sum(m)
sum_y = np.sum(delta_n)
sum_xy = np.sum(m * delta_n)
sum_x2 = np.sum(m * m)

# 计算斜率k和截距b
k = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
b = (sum_y - k * sum_x) / n

print(f"最小二乘法计算结果：")
print(f"斜率 k = {k:.8f}")
print(f"截距 b = {b:.8f}")

#u(E)/E的计算
u_L=1e-3/np.sqrt(3)
u_m=2.5e-4/np.sqrt(3)
u_D=1e-3/np.sqrt(3)
u_K=4e-4/np.sqrt(3)
u_d_a=np.sqrt(((3.85*10e-4-d)**2+(3.85*10e-4-d)**2+(3.86*10e-4-d)**2)/2)
u_d_b=4e-6/np.sqrt(3)

before_sq=(u_L/L)**2+(u_D/D)**2+(u_m/0.5)**2+(2*u_d_a/d)**2+(2*u_d_b/d)**2+(u_K/K)**2
u_E_over_E=np.sqrt(before_sq)
print(f"相对不确定度 u(E)/E = {u_E_over_E:.8f}")
