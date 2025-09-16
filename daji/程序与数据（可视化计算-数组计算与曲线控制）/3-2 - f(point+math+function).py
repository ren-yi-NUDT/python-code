import matplotlib.pyplot as plt
from math import sin, cos, radians


def f(x):
    result = sin(x/5.0)
    result += (sin(x/2.0)*cos(x/3.0))/(1.2+sin(x/2.0))
    return result

x = range(0, 360)
y = [f(radians(e)) for e in x]
plt.plot(x, y, '.')
plt.show()
