# -*- coding: utf-8 -*-
from matplotlib.pyplot import *
from numpy import *
from pylab import *
mpl.rcParams['font.sans-serif']= ['SimHei']

education  = ['未上过学', '小  学', '初  中', '高  中', '大学专科', '大学本科', '研究生']
womenCount = [2052380, 11315444, 20435242, 7456627, 3014264, 1972395, 185028]
birthMen = [2795259, 12698141, 13982478, 2887164, 903910, 432333, 35915]
birthWomen = [2417485, 11000637, 11897674, 2493829, 786862, 385718, 32270]
liveMen = [2717613, 12477914, 13847346, 2863706, 897607, 429809, 35704]
liveWomen = [2362007, 10854232, 11815939, 2480362, 783225, 384158, 32136]

x = arange(len(education))
y = womenCount
xlabels = education

fig = figure(figsize=[12,7])    # 画幅大一点，以便显示清晰各部分内容
subplot(221)
pie(y, labels=xlabels)

subplot(222)
birth = array(birthMen) + array(birthWomen)
plot(x, birth, 'r')

live = array(liveMen) + array(liveWomen)
plot(x, live, 'b')
xticks(x, xlabels)
#axis([0,len(x), min(birth+live)-1000, max(birth+live)+1000])

subplot(223)
birthrate = (1.0*birth) / (1.0*array(womenCount))
plot(x, birthrate, 'c')
xticks(x, xlabels)

subplot(224)
liverate = (1.0*live) / (1.0*birth) * 100
plot(x, liverate, 'm')
xticks(x, xlabels)

show()
