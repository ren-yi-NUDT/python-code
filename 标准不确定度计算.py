import numpy as np
data_ls=np.array([[505.95,506.01,506.01],[506.53,506.36,506.38]])
data_size=2
data_lenth=[3,3]
mu_a=[]
mu_a_average_2=[]
for i in range(data_size):
    average=sum(data_ls[i])/data_lenth[i]
    mu_a.append(sum((data_ls[i]-average)**2/(data_lenth[i]*(data_lenth[i-1]))))
    mu_a_average_2.append((mu_a[i]/average)**2)
    print(f"第{i+1}组数据的ave为{average}，不确定度为{mu_a[i]}，除以average后的平方值为{(mu_a_average_2[i])}")
    
    print(f"第{i+1}组数据的ave为{average}，不确定度为{mu_a[i]}，除以average后的平方值为{(mu_a_average_2[i])+(0.071/average)**2}")
    print(f"第{i+1}组数据的ave为{average}，不确定度为{mu_a[i]}，除以average后的平方值为{(mu_a_average_2[i])+(0.068/average)**2}")

mu_average_2_rs=1.9689693515132696e-08
mu_average_2_rs_sub=1.8044131033424954e-08

print(np.sqrt(mu_average_2_rs+mu_average_2_rs_sub)/2)