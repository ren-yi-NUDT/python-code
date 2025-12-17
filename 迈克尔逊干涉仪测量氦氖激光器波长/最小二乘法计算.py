import numpy as np

lmbda_theory=632.8*1e-9  #理论波长632.8nm

#处理原始数据
k_raw=np.array([0,30,60,90,120,150,180,210,240,270,300])
d_raw=np.array([56.08300,56.09261,56.10210,56.11145,56.12000,56.12950,56.13890,56.14827,56.15727,56.16679,56.17675])*1e-3

#计算delta_d与delta_k
delta_k=np.array([30]*10)
delta_d=np.array([])
for i in range(10):
    delta_d=np.append(delta_d,d_raw[i+1]-d_raw[i])
print(f"经计算得到的delta_d为：{delta_d},分别对应30条条纹的增量")

#使用最小二乘法计算波长
n = len(k_raw)
sum_x = np.sum(k_raw)
print(f"sum_x={sum_x:.10f}")
sum_y = np.sum(d_raw)
print(f"sum_y={sum_y:.10f}")
sum_xy = np.sum(k_raw * d_raw)
print(f"sum_xy={sum_xy:.10f}")
sum_x2 = np.sum(k_raw * k_raw)
print(f"sum_x2={sum_x2:.10f}")

# 计算斜率K和截距b
K = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
b = (sum_y - K * sum_x) / n

print(f"最小二乘法计算结果：")
print(f"斜率 K = {K:.10f}")
print(f"截距 b = {b:.10f}")

print("参考公式：lambda=2*delta_d/delta_k=2*K")
print(f"根据最小二乘法计算得到的波长为：{2*K:.10f}")
print(f"即波长为{2*K*1e9:.3f}nm")

#计算百分误差
percent_error=np.abs(2*K-lmbda_theory)/lmbda_theory*100
print(f"百分误差为：{percent_error:.3f}%")

#计算标准不确定度
print(f"delta_d的平均值为：{delta_d.mean():.10f}")
ua_delta_d=sum(((delta_d-delta_d.mean())**2)/8)**0.5
print(f"delta_d的a类标准不确定度为：{ua_delta_d*1e9:.15f}nm")

#计算u(lambda)
u_lambda_lambda=np.sqrt(pow(ua_delta_d/delta_k.mean(),2)+pow(50*1e-9/np.sqrt(3)/delta_k.mean(),2))
print(f"u(lambda)={u_lambda_lambda*1e9:.15f}nm")
print(f"最终结果为：lambda={(2*K)*1e9:.10f}±{(u_lambda_lambda)*1e9:.10f}nm")