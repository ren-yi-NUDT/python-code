import matplotlib.pyplot as plt
import numpy as np
t=np.linspace(-4*np.pi,4*np.pi,100)
theta=t+np.pi/6
ruo=np.sin(6*t/5-np.pi/5)**2-np.cos(6*t)**3
plt.subplot(111,projection='polar')
plt.plot(theta,ruo,'r')
plt.show()