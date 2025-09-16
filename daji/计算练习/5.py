from numpy import *

def trapezint(f, a, b):
    return (f(a)+f(b))*(b-a)/2
print('{:.4f}'.format(trapezint(exp,0,log(3))))
print('{:.4f}'.format(trapezint(cos,0,pi)))
print('{:.4f}'.format(trapezint(sin,0,pi/2)))      
