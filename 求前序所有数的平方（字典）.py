n=int(input("请输入一个正整数,求这个数(含）以前的所有数的平方"))
dic={}
for i in range(1,n+1):
    dic[i]=i**2
print(dic)
#字典的元素添加方法