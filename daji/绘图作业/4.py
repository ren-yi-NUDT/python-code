import matplotlib.pyplot as plt
import numpy as np
t=np.linspace(0,2*np.pi,100)
x=np.sin(3*t)*np.sin(t)
y=np.sin(3*t)*np.cos(t)
plt.plot(x,y,'r')
plt.show()