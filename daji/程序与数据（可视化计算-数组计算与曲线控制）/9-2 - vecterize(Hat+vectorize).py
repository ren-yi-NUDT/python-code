from matplotlib.pyplot import plot, show, axis
from numpy import *

def N(x):
    if x < 0:
        return 0.0
    elif 0 <= x < 1:
        return x
    elif 1 <= x < 2:
        return 2-x
    elif x>=2:
        return 0.0

x = arange(-3, 6)
y = vectorize(N)(x)
plot(x, y, '-')
axis([-4,7,-0.1, 1.1])
show()

