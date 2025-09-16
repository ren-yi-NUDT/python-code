import matplotlib.pyplot as plt
from numpy import array, sin, radians

x = array(range(-5*360, 5*360))
y = sin(radians(x))
plt.plot(x, y, 'b-')
plt.show()
