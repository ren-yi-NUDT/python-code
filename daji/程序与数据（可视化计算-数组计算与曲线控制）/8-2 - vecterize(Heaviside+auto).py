from matplotlib.pyplot import plot, show, axis
from numpy import *

def H(x):
    return (0 if x<0 else 1)

H_vec = vectorize(H)

x = arange(-3, 3)
y = H_vec(x)
plot(x, y, '-')
axis([-4,4,-0.1, 1.1])
show()

