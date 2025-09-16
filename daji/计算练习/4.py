'''
'''
def taloy(x,n):
    sum=1
    for i in range (1,n+1):
        sum*=1/i
    return x**n*sum
n=0
sum1=0
while taloy(2,n)>10**-6:
    sum1+=taloy(2,n)
    n+=1
print(sum1)
