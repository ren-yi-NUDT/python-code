# -*- coding: cp936 -*-
from matplotlib.pyplot import *
from numpy import *
# 采用matplotlib作图时默认设置下是无法显示中文的，凡是汉字都会显示成方块。
# 实际上，matplotlib是支持unicode编码的，不能正常显示汉字主要是没有找到合适的中文字体。
# 可以直接修改配置文件matplotlibrc，更推荐以下的动态设置方式。
from pylab import *
mpl.rcParams['font.sans-serif']= ['KaiTi']

xstring = '2015年	2014年	2013年	2012年	2011年	2010年	2009年	2008年	2007年	2006年	2005年	2004年	2003年	2002年	2001年	2000年'
ystring = '6793	6324	6237	5790.99	5357.1	5032	4681	3800	3863.9	3366.79	3167.66	2778	2359	2250	2170	2112'

y = ystring.split()
y.reverse()
y = [float(e) for e in y]

#对于python 2.7版本，汉字显示处理方法：
#方法一：刻度不要有汉字：
#xstring = xstring.replace('年', '')
#方法二：汉字用unicode编码：
#xstring = unicode(xstring.decode('cp936'))
xstring = xstring
xlabels = xstring.split()
xlabels.reverse()
x = range(len(xlabels))
xticks(x, xlabels, rotation = 40)

bar(x, y, color = '#ff7f50')
show()
