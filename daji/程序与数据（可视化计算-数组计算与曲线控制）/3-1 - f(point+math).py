import matplotlib.pyplot as plt
from math import sin, cos, radians

x = range(0, 360)
y = [sin(radians(e)/5.0)+(sin(radians(e)/2.0)*cos(radians(e)/3.0))/(1.2+sin(radians(e)/2.0)) for e in x]
plt.plot(x, y, '.')
plt.show()

