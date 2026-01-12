import numpy as np

###############################对转动惯量的理论值进行计算###############################
K = 0.051780                                                    # 数据来源于最小二乘法计算结果
m_pillar = 358.6*1e-3
m_cylindar = 617.5*1e-3

r_pillar = 10.000*1e-2/2
r_cylindar_o = 10.020*1e-2/2
r_cylindar_i = 9.430*1e-2/2

I_pillar = 1/2*m_pillar*r_pillar**2                             # 圆柱体转动惯量 I=1/2*m*r**2
I_cylindar = 1/2*m_cylindar*(r_cylindar_i**2+r_cylindar_o**2)   # 圆筒转动惯量 I=1/2*m*(r内**2+r外**2)

###############################对转动惯量的测算值进行计算###############################
T_pillar = 0.8343
T_cylindar = 1.1982
T_plate=0.6019
T_bullet = 1.6002

I_plate_measure = T_plate**2*K/(4*np.pi**2)
I_pillar_measure = T_pillar**2*K/(4*np.pi**2) - I_plate_measure
I_cylindar_measure = T_cylindar**2*K/(4*np.pi**2) - I_plate_measure
I_bullet_measure = T_bullet**2*K/(4*np.pi**2) - I_plate_measure


###############################误差分析###############################
error_pillar = abs(I_pillar-I_pillar_measure)/I_pillar*1e2
error_cylindar = abs(I_cylindar-I_cylindar_measure)/I_cylindar*1e2

print("\n")
print(f"载物台转动惯量测算值为：{I_plate_measure:.6f}\n")

print(f"弹头转动惯量测算值为：{I_bullet_measure:.6f}\n")


print(f"圆柱体转动惯量理论值为：{I_pillar:.6f}")
print(f"圆柱体转动惯量测算值为：{I_pillar_measure:.6f}")
print(f"圆柱体转动惯量百分误差为：{error_pillar:.6f}%\n")

print(f"圆筒转动惯量理论值为：{I_cylindar:.6f}")
print(f"圆筒转动惯量测算值为：{I_cylindar_measure:.6f}")
print(f"圆筒转动惯量百分误差为：{error_cylindar:.6f}%\n")



