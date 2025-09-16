from matplotlib.pyplot import plot, show, axis
from numpy import arange, zeros

def H(x):
    return (0 if x<0 else 1)

def H_loop(x):
    r = zeros(len(x))
    for i in range(len(x)):
        r[i] = H(x[i])
    return r

x = arange(-3, 3)
y = H_loop(x)
plot(x, y, '-')
axis([-4,4,-0.1, 1.1])
show()

