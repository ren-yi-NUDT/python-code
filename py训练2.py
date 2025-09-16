a=int(input("a=?"))
n=int(input("n=?"))
b=0
c=0
for i in range(1,n+1):
    b+=a*10**(i-1)
    c+=b
    print(b)
print("以上几个数相加的结果是："+str(c))