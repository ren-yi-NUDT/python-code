import matplotlib.pyplot as plt
import numpy as np
t=np.linspace(0,2*np.pi,100)
ruo=np.sin(3*t)
plt.subplot(111,projection='polar')
plt.plot(t,ruo,'r')
plt.show()