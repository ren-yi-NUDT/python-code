import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(0,3,100)
y1=np.sqrt(x)*np.sin(x)
y2=x**2*np.exp(-1*x**2)
plt.plot(x,y1,'r')
plt.plot(x,y2,'b--')
plt.show()