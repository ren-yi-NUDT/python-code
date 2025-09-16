from matplotlib.pyplot import plot, show, axis
from numpy import *

def H(x):
    return x>=0

x = arange(-3, 3)
y = H(x)
plot(x, y, '-')
axis([-4,4,-0.1, 1.1])
show()

