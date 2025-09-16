from matplotlib.pyplot import plot, show
from numpy import arange

def H(x):
    return (0 if x<0 else 1)

x = arange(-3, 3)
y = H(x)
plot(x, y, '-')
show()

