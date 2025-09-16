import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib import pyplot as plt
fig=plt.figure()

x=np.arange(0,100,0.1)
y=np.sin(x)
def update(frames):
    plt.plot(x[frames-30:frames],y[frames-30:frames],'r')
ami=FuncAnimation(fig,update,frames=len(x),interval=50)
plt.show()
