import matplotlib.pyplot as plt
import numpy as np

#示例函数
def f(x):
    return x+1+0.5*x**2
def g(x):
    return np.exp(x)

x=np.linspace(-5,5,100)
y1=f(x) ; y2=g(x)

plt.figure()   #初始化图表，可以在设置图表大小，例：plt.figure(figsize=(8,6))

#绘图
plt.plot(x,y1,color='r',linestyle='-',label='0.5*x**2+x+1')
plt.plot(x,y2,color='b',linestyle='--',label='exp(x)-x')

'''
参数说明：
color  颜色（见pic1） ； linestyle(ls)  线形（见pic1） ； marker 点的标记形式（见pic1） ；
linewidth(lw) 线宽 ；markersize(ms)  标记大小 ； markerfacecolor(mfc)  标记填充颜色 ；
markeredgecolor(mec)  标记边缘颜色
alpha=None 透明度,范围0-1 ； label  标签 ; zorder 控制绘图顺序
'''

#显示图例
plt.legend()

'''
参数说明
loc=’best' 图例位置（见arg.txt）  ; bbox_to_anchor=None 一个(x,y)坐标对，指定图例相对于loc的位置
ncol=1 图例的列数 ； prop=None 字体 ； fontsize=1 字体大小 ； labelcolor 字体颜色
frameon=True 是否显示图例边框 ； fancybox=False 图例边框是否为圆角 ； shadow=False 图例是否有阴影
framealpha=1.0 设置边框透明度 ；borderpad=0.5 图例内容和边框的间距
labelspacing=0.5 图例内容垂直间距 ； handlelength=2.0 图例中的句柄长度 ； handletextpad=0.8 文本和句柄间距
boderaxespad=0.5 边框和轴域间距 ； columnspacing=2.0 多列图例中列与列间距
title=None 图例标题 ； title_fontsize=None 标题字体大小 ； alignment='center' 图例中文本的对齐方式（见arg.txt）
'''

#添加标题
plt.title('function')
#坐标轴标签
plt.xlabel('x')
plt.ylabel('y')
#显示图像
plt.show()
