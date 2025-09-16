'''
请编程求出序列1/2, 3/4, 5/6, 7/8, 9/10, 11/12, ...前12项之和，
并打印输出。
'''
def f(x):
    return 1-1/(2*x)
sumfx=0
for i in range(1,13):
    sumfx+=f(i)
print(sumfx)