import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(0,3,100)
y1=np.sqrt(x)*np.sin(x)
y2=x**2*np.exp(-1*x**2)
x1_=x*np.cos(np.radians(20))-y1*np.sin(np.radians(20))
y1_=x*np.sin(np.radians(20))+y1*np.cos(np.radians(20))
x2_=x*np.cos(np.radians(50))-y2*np.sin(np.radians(50))
y2_=x*np.sin(np.radians(50))+y2*np.cos(np.radians(50))
plt.plot(x1_,y1_,'r')
plt.plot(x2_,y2_,'b--')
plt.show()