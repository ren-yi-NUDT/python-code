# -*- coding: utf-8 -*-
from matplotlib.pyplot import *
from numpy import *
# 采用matplotlib作图时默认设置下是无法显示中文的，凡是汉字都会显示成方块。
# 实际上，matplotlib是支持unicode编码的，不能正常显示汉字主要是没有找到合适的中文字体。
# 可以直接修改配置文件matplotlibrc，更推荐以下的动态设置方式。
from pylab import *
mpl.rcParams['font.sans-serif']= ['KaiTi']

xstring = '2015年	2014年	2013年	2012年	2011年	2010年	2009年	2008年	2007年	2006年	2005年	2004年	2003年	2002年	2001年	2000年'
n = 6
ystring = ['']*n
ystring[0] = '6793	6324	6237	5790.99	5357.1	5032	4681	3800	3863.9	3366.79	3167.66	2778	2359	2250	2170	2112'
ystring[1] = '6473	5933	5850	5429.93	4993.17	4725	4459	3576	3645.18	3119.25	2936.96	2608	2197	2092	2017	1948'
ystring[2] = '15157	12965	12591	11460.19	10993.92	10934	9662	7801	7471.25	6584.93	5833.95	5576	4145	4154	4348	4288'
ystring[3] = '12914	11826	12997	12306.41	12327.28	11406	10608	8378	8667.02	8052.78	6922.52	5744	4196	4336	4588	4751'
ystring[4] = '9566	9817	9777	9020.91	8488.21	7747	6871	5886	5773.83	5246.62	5021.75	3884	3675.14	3488.57	3273.53	3260.38'
ystring[5] = '4845	5177	4907	4305.73	4182.11	4099	3671	3219	3351.44	3131.31	2829.35	2235	2240.74	1918.83	2033.08	1864.37'

labels = [u'商品房平均销售价格', u'住宅商品房平均销售价格', u'别墅、高档公寓平均销售价格', u'办公楼商品房平均销售价格', u'商业营业用房平均销售价格', u'其他商品房平均销售价格']
xstring = xstring
# 年份切分
xlabels = xstring.split()
# 年份序列倒序排列，从小到大
xlabels.reverse()

x, y = [[]]*n, [[]]*n
colors = ['#ff7f50', '#87cefa', '#DA70D6', '#32CD32', '#6495ED', '#FF69B4']
for i in range(n):
    x[i] = arange(0+i, n*len(xlabels), n)
    y[i] = ystring[i].split()
    y[i].reverse()
    y[i] = [float(e) for e in y[i]]
    w = 0.8
    bar(x[0]+i*w, y[i], width = w, color = colors[i])
axis([0, n*len(xlabels), 1450, 15300])
xticks(x[0], xlabels, rotation = 40)
legend(labels, loc = 'upper left')
show()
