import matplotlib.pyplot as plt
from math import sin, cos, radians

x = range(0, 360)
y1 = [sin(radians(e)) for e in x]
y2 = [cos(radians(e)) for e in x]

plt.plot(x, y1, 'b-')
plt.plot(x, y2, 'r--')
plt.show()
