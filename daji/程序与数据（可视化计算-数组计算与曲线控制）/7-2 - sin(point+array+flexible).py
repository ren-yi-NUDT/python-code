from matplotlib.pyplot import plot, show, title
from numpy import sin, linspace

# try point numbers: 21, 201, 2001, 20001, 200001
x = linspace(0.0001, 0.1, 21)
y = sin(1/x)
plot(x, y, '.')
title('%d points'%len(x))
show()

