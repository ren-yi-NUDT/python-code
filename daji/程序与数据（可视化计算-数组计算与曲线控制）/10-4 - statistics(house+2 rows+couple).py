# -*- coding: utf-8 -*-
from matplotlib.pyplot import *
from numpy import *
# 采用matplotlib作图时默认设置下是无法显示中文的，凡是汉字都会显示成方块。
# 实际上，matplotlib是支持unicode编码的，不能正常显示汉字主要是没有找到合适的中文字体。
# 可以直接修改配置文件matplotlibrc，更推荐以下的动态设置方式。
from pylab import *
mpl.rcParams['font.sans-serif']= ['KaiTi']

xstring = '2015年	2014年	2013年	2012年	2011年	2010年	2009年	2008年	2007年	2006年	2005年	2004年	2003年	2002年	2001年	2000年'
y1string = '6793	6324	6237	5790.99	5357.1	5032	4681	3800	3863.9	3366.79	3167.66	2778	2359	2250	2170	2112'
y2string = '6473	5933	5850	5429.93	4993.17	4725	4459	3576	3645.18	3119.25	2936.96	2608	2197	2092	2017	1948'

labels = [u'商品房平均销售价格', u'住宅商品房平均销售价格']
xstring = xstring
# 16个年份切分
xlabels = xstring.split()
# 年份序列倒序排列，从小到大
xlabels.reverse()

x = arange(len(xlabels))

y1 = y1string.split()
y1.reverse()
y1 = [float(e) for e in y1]

y2 = y2string.split()
y2.reverse()
y2 = [float(e) for e in y2]

w = 0.5
bar(2*x, y1, width = 0.4, color = '#ff7f50')
bar(2*x+w, y2, width = 0.4, color = '#87cefa')

axis([0, 2*len(x), 1450, 15300])
xticks(2*x, xlabels, rotation = 40)
legend(labels, loc = 'upper center')
show()
