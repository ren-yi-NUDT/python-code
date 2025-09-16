import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation
s_list=np.linspace(2,0.2,20)
def func(frame):
    s=s_list[frame%20]
    x=np.linspace(-6,6,500)
    m=0
    y=1/np.sqrt(2*np.pi)*np.exp(-1/2*((x-m)/s)**2)/s
    plt.plot(x,y)
    
fig= plt.figure(figsize = [12, 6])
ani = matplotlib.animation.FuncAnimation(fig,func,frames=range(20),interval=0.1)
plt.show()