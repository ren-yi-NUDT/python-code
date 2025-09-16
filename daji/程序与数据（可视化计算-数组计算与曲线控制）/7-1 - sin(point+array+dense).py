from matplotlib.pyplot import plot, show, title
from numpy import sin, linspace

# try point numbers: 21, 201, 2001, 20001
x = linspace(0, 10, 21)
y = sin(x)
plot(x, y, '.')
title('%d points'%len(x))
show()

