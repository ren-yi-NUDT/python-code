a=1
b=1
n=int(input("请输入需求的斐波那契数列项数:"))
for i in range(n):
    print(a,end=" ")
    res=a
    a=b
    b+=res
