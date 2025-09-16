import matplotlib.pyplot as plt
from math import sin, radians

x = range(-5*360, 5*360)
y = [sin(radians(e)) for e in x]
plt.plot(x, y, '-')
plt.show()
