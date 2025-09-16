import numpy as np
from matplotlib import pyplot as plt
xlist=[0]
ylist=[0]
x=0
def dog(xlist,ylist,i=1):
    delt=0.1
    i=len(xlist)
    xi=xlist[-1]
    yi=ylist[-1]
    costheta=(20-xi)/np.sqrt((3*i*delt-yi)**2*(20-xi)**2)
    sintheta=(3*i*delt-yi)/np.sqrt((3*i*delt-yi)**2*(20-xi)**2)
    xii=xi+4.5*delt*costheta
    yii=yi+4.5*delt*sintheta
    xlist.append(xii)
    ylist.append(yii)
    return xlist,ylist,xii
while x<20:
    xlist,ylist,x=dog(xlist,ylist)
plt.plot(xlist,ylist,'r',label='dog')
y=ylist[-1]
plt.plot([20,20],[0,y],'b',label='rabbit')
plt.scatter(20,y)
plt.text(14,y,'where they meet',fontsize=10)
plt.plot([20,20],[y,y+2000],color='b')
plt.legend()

plt.show()

