a=int(input("请输入数字a"))
b=int(input("请输入数字b"))
a1=a
b1=b
res=a1%b1
while res!=0:
    a1=b1
    b1=res
    res=a1%b1
print('a与b的最大公约数是'+str(b1))
