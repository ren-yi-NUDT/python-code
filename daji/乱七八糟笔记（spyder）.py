#%%
name = "Alice"
age = 25
print("%s is %d years old." % (name, age))     #实现%占位输出
#%%
a=[1,2,3,4,5]
a.insert(2,1)                                  #在索引2插入1这个元素
a.append(2222)                                 #在末尾插入2222
b=a+[2,2,2]                                    #列表相加操作
for c in b:
    print("element:",c)                        #打印b中的所有元素
#%%
from math import *
g=9.8
t=2
m=0.25
mu=0.5
x=m/mu*log(cosh(sqrt(mu*g/m)*t))
print("{:.2f}".format(x))
#%%
import math
print(dir(math))
print(help(math.radians))
#%%
print(help(map))
#%%
from math import *

def position_of_the_ball(V0,a):                                                  #V0:初始速度   a：初始角度（单位为度）
    g=9.8

    theta=a/180*pi
    y0=5
    x=3
    y=x*tan(theta)-1/(2*V0**2)*g*x**2/(cos(theta)**2)+y0
    return y
for v0 in range(10,21,1):
    print("当速度为"+str(v0)+"米每秒时:",end="\t")
    for a_ in range(0,90,30):
        position=position_of_the_ball(v0, a_)
        print("当角度为"+str(a_)+"时位置是{:.2f}米".format(position),end="\t")     #实现format格式化输出
    print("")

#%%
a=input()
list_a=a.split()
b,c,d=map(int,list_a)
print("{: >8}{: >8}{: >8}".format(b,c,d),sep=(" "))
#%%
import numpy as np
a=np.float32(input())
print("{:.3f}".format(a))
#%%

lista=input()
lista_str=lista.split()
a,b=map(int,lista_str)
print(a+b)
#%%
#计算三角形面积
lista=input()
lista_str=lista.split()
a,b,c,d,e,f=map(float,lista_str)
x1=c-a
y1=d-b
x2=e-c
y2=f-d
s=abs(x1*y2-x2*y1)/2
print("{:.2f}".format(s))
#%%
list1=input()
list_=list1.split()
b,c,d=map(int,list_)
#%%
score = list(map(int,input().split()))
#%%
#判断一年中的第几天（输入格式：2019-09-02）
year,month,day=map(int,input().split("-"))
sum_day=0
if year%4==0 and year%100!=0:
    sum_day+=day
    for i in range(1,month):
        if i==1:
            sum_day+=31
        if i==2:
            sum_day+=29
        if i==3:
            sum_day+=31
        if i==4:
            sum_day+=30
        if i==5:
            sum_day+=31
        if i==6:
            sum_day+=30
        if i==7:
            sum_day+=31
        if i==8:
            sum_day+=31
        if i==9:
            sum_day+=30
        if i==10:
            sum_day+=31
        if i==11:
            sum_day+=30
        
if year%400==0:
    sum_day+=day
    for i in range(1,month):
        if i==1:
            sum_day+=31
        if i==2:
            sum_day+=29
        if i==3:
            sum_day+=31
        if i==4:
            sum_day+=30
        if i==5:
            sum_day+=31
        if i==6:
            sum_day+=30
        if i==7:
            sum_day+=31
        if i==8:
            sum_day+=31
        if i==9:
            sum_day+=30
        if i==10:
            sum_day+=31
        if i==11:
            sum_day+=30
       
else:
    sum_day+=day
    for i in range(1,month):
        if i==1:
            sum_day+=31
        if i==2:
            sum_day+=28
        if i==3:
            sum_day+=31
        if i==4:
            sum_day+=30
        if i==5:
            sum_day+=31
        if i==6:
            sum_day+=30
        if i==7:
            sum_day+=31
        if i==8:
            sum_day+=31
        if i==9:
            sum_day+=30
        if i==10:
            sum_day+=31
        if i==11:
            sum_day+=30
print(sum_day)
#%%
#列表数掐头去尾求长度
lista=eval(input())  #eval（）用于执行字符串中所可能包含的操作
lista.sort()         #sort（操作，排序方法） 用于排序，（）中可以补充在每个元素排序前所要执行的函数以及排序方法（reverse=  Fause：升序-数左小右边大/True：降序-左大右小）
lista.pop(0)         #pop（）去掉索引为括号内值的项
lista.pop(-1)
print(len(lista))
#%%
                     #map（操作，被操作列表对象）函数用于遍历列表中的每一个元素并每次return一个值
list1=input().split()
for i in list1:
    print(type(i))   #此时列表中的元素均为字符串形式
list2=map(int,input().split())
for i in list2:
    print(type(i))   #此时元素为整型
#%%
x,n=map(int,input().split())
remain_days=n-x+1
remain_weeks=remain_days//7
extra_days=remain_days%7
sum_days=0
if extra_days<=5:
    sum_days+=extra_days
else :
    sum_days+=5
if x<=5:
    sum_days+=5-x
sum_days+=remain_weeks*5
print(sum_days*250)
'''有一只小鱼，它平日每天游泳250公里，周末休息（实行双休日)，假设从周 x(1≤x≤7) 开始算起，过了 n(n≤10 **6)天以后，小鱼一共累计游泳了多少公里呢？'''
    #未完成，算法有错误
#%%
import time
start=time.time()
def bmi(hei,wei):
    bmi=wei/hei**2
    return bmi
h,w=map(float,input().split(","))
b=bmi(h,w)
print("BMI数值为：{:.2f}".format(b))
if b<18.5:
    print("BMI指标为：国际'偏瘦'",end=",")
if b>=18.5 and b<25:
    print("BMI指标为：国际'正常'",end=",")
if b>=25 and b<30:
    print("BMI指标为：国际'偏胖'",end=",")
if b>=30:
    print("BMI指标为：国际'肥胖'",end=",")
if b<18.5:
    print("国内'偏瘦'")
if b>=18.5 and b<24:
    print("国内'正常'")
if b>=24 and b<28:
    print("国内'偏胖'")
if b>=28:
    print("国内'肥胖'")
duration=time.time()-start
print(duration)
    #%%
list_a=list(map(int,input().split()))

list_a.sort()
print(list_a[-1])
#%%
'''如果  a  是一个字符串， print(a[::-1])  会将字符串  a  反转后输出。
 
原因是切片操作  [::-1]  中，第一个冒号表示从整个字符串的起始位置开始，第二个冒号表示到整个字符串的结束位置，
而步长为  -1  表示从后往前遍历。格式:list[start:stop:step]
这样就可以依次取出字符串中的字符，从而实现字符串的反转。'''
#%%
article = input()  
alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']  #创建一个列表用来储存字母表  
for monogram in alphabet :                         #遍历该字母表 
    print(article.count(monogram) , end = " ")     #输出其出现的次数     
'''利用count函数可以输出列表中元素的个数list。count（）'''
#%%
n=int(input())
res=0
total=n
while n>=3:
    
    total=n//3+total
    n=n//3+n%3
total+=n
print(total)
#%%
'''题目：总共 n 张牌;
双方轮流抓牌；
每人每次抓牌的个数只能是 2 的幂次，即 1,2,4,8,16 等。
抓完牌，胜负结果也出来了，最后抓完牌的人为胜者；
假设小明和小华都足够聪明，并且每次都是小明先抓牌，请问谁能赢呢？'''
'''解析：该题为博弈题，博弈最常用的是PN分析和SG值。
这题用PN分析做的。
所谓P点就是必败点，就是假如这个人面对这个点，这个人必败。
N点就是必胜点，就是可以必胜。
N点总可以有一种方法到达P点。就是说假如自己这个是N点，就是必胜点，那肯定有一种方法变成P点，让对方必败。否则就不叫必胜点了。
相反P点只能到达N点。
首先对于本题：先找终结点0，0是P点。能够一步到达P点的是N点。所以 1 2 4 8 16····都是N点。
接下来找下一个P点。。。3没有标记，肯定是P点了。。。这样类推下去。'''
#%%
b=[1,2,3,44,44]
c={}
for w in b: #遍历整个列表中的所有单词  
    c[w]=c.get(w,0)+1 

d=list(c.items())                                    #list(dictionary.items())可以返回一个以元组形式对应键值对的列表
d.sort(key=lambda x:x[1],reverse=False)              #key是小写，True False是大写开头
s1,s2=d[0]
print("第一项是："+str(s1),'第二项是：'+str(s2))       #如何实现列表嵌套中元组的分项打印
                                     #如何实现列表嵌套中列表的分项打印
#%%
article=input()
alphabet={}
for w in article:
    alphabet[w]=alphabet.get(w,0)+1
list1=list(alphabet.items())
list1.sort(key=lambda x:x[1],reverse=True)     #以每个元组的第二项进行排序
aa,maxn=list1[0]
bb,minn=list1[-1]
value=maxn-minn

res=0
for i in range(2,value):                       #
    if value%i==0:                             #
        res+=1                                 #判断是否为质数
        
if res==0 and value>=2:
    print("Lucky")
    print(value)
else:
    print('No Answer')
    print(0)
#%%
def f(n):
    k=1
    a=11
    b=18
    while k<=n:
        res=a
        a=b
        b=b+res 
        k+=1
    return res 
x=int(input())
if f(x)%3==0:
    print("yes")
else:
    print("no")                                  #斐波那契又来了（尽量避免递归函数调用，会超时）
                                                 #可以用yeild生成器来减少计算复杂度
'''第一种方法，按表达式通过定义函数计算：定义一个函数计算 F(i) ，而后用一个循环将这些计算结果累加。
因为计算 F(i) 需要 O(i) 次加法，这使得整个运算的复杂度为 O(n **2) 。

第二种方法，使用全局变量：将当前的 i、F(i)、F(i+1) 分别保存在全局变量 i、a、b 中，可以获得时间开销为 O(n) 的算法。
然而，这种方法不具有扩展性 —— 当需要存储的全局变量非常多的时候，会破坏程序的数据封装性。
可以用yeild生成器来减少计算复杂度'''
#%%
from math import sin, cos
delX = 0.001

x = float(input())

def diff(f):
#请在此添加代码，求出函数f的导数
#********** Begin *********#
    
    return lambda x:(f(x+delX)-f(x-delX))/(2*delX)   #lambda 匿名函数的使用
   


#**********  End  *********#

print("%.2f"%(diff(sin)(x)))
#%%
def fib():
    a = 1
    b = 1
    yield a            # 第一次的返回值
    yield b            # 第二次的返回值
    while True:
        a,b = b, a+b
        yield b        # 后面项的返回值
s = 0
f = fib
n = input()
for i in range(n+1):
    s += next(f)
print(s)
'''yeild的用法：在函数中，每碰到一个yeild就停止一次返回这个值'''
'''一、函数定义部分
 
 def fib(): 定义了一个名为 fib 的函数。
 
- 首先在函数内部初始化两个变量 a = 1 和 b = 1 。
-  yield a 和 yield b 分别返回初始值 1 和 1，这意味着第一次和第二次调用这个生成器时，将分别得到 1 和 1。
- 接着进入一个无限循环 while True: ，在循环中执行 a, b = b, a + b ，不断更新 a 和 b 的值，使其分别变为下一个斐波那契数，然后通过 yield b 返回每次更新后的 b 值，即后续的斐波那契数。
 
二、主程序部分
 
-  s = 0 初始化变量 s 为 0，用于累加斐波那契数。
-  f = fib 将函数 fib 赋值给变量 f ，但此时并没有调用函数，只是为了方便后续调用生成器。
-  n = input() 从用户那里获取一个输入，假设输入的是一个整数。
-  for i in range(n + 1): 这个循环会遍历从 0 到 n 的整数序列。注意这里如果 n 不是整数类型，可能会引发错误。在循环中，每次调用 next(f) 获取生成器 f 的下一个值，并累加到 s 中。
- 最后，程序打印出 s 的值，即前 n + 1 个斐波那契数的和。'''
#%%
class Solution(object):
    def summaryRanges(self, nums=[0,1,2,4,5,7]):
        len0=0
        out_list=[]
        while len0<=len(nums):
            if nums[len0+1]-nums[len0]==1:
                len1=len0+1
                while nums[len1]-nums[len0]==1:
                    len1+=1
                out_list.append("%s->%s"%(nums[len0],nums[len1]))
                len0=len1+1
            else:
                out_list.append(str(nums[len0]))
                len0+=1
        print(out_list)
#%%
class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        if not nums:
            return []
        n = len(nums)
        ans = []
        start = end = nums[0]
        i = 0
        while i < n:
            current = nums[i]
            if i + 1 < n and nums[i + 1] == current + 1:
                end = current
            else:
                if start!= end:
                    ans.append(f'{start}->{end}')
                else:
                    ans.append(str(start))
                if i + 1 < n:
                    start = end = nums[i + 1]
            i += 1
        return ans
    #%%
import random
list_length = random.randint(1, 10)
random_list = []
for _ in range(list_length):
    choice = random.randint(1, 3)
    if choice == 1:
        random_list.append(random.randint(0, 100))
    elif choice == 2:
        random_list.append(''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(3, 8))))
    else:
        num = random.randint(0, 100)
        str_part = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(3, 8)))
        random_list.append(f'{str_part}{num}')
print(random_list)
#%%
import numpy as np
#生成在区间[1, 10]中，10个等间隔的值
print(np.linspace(1, 10, 10))
#%%
#使用之前不要忘记导入所需要的包
import matplotlib.pyplot as plt
#将点(1, 3)和(2, 4)连接起来
plt.plot([1, 2], [3, 4])
#将图形显示
plt.show()
#取区间[-5, 5]内等间隔的100个点
x = np.linspace(-5, 5, 100)
#计算横坐标在函数y=x^2上对应的函数值
y = x**2
#绘制y=x^2的图形
plt.plot(x, y)
plt.show()
#%%
def solve(self, v0, g):
    import numpy as np
    from matplotlib import pyplot as plt
    x=np.array(np.linspace(0,2*v0/g,50))
    y=x*v0-1/2*g*x**2
    plt.plot(x,y)
    plt.xlabel('time(s)')
    plt.ylabel('height(m)')
    plt.show()
    #%%
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')

# 将图例放置在右上角
plt.legend(loc='upper right')

plt.show()
#%%
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# 不设置 label 参数，直接绘制曲线
plt.plot(x, y1, 'r-')
plt.plot(x, y2, 'b--')

plt.title('Multiple Functions without Legend')
plt.xlabel('X')
plt.ylabel('Y')

plt.show()
#%%
import matplotlib.pyplot as plt
import numpy as np
########## Begin ##########
import math as m
e=m.e
pi=m.pi
a,b,n=-3,3,21
X=list(range(a,b+1,(b-a)/(n-1)))
Y=[(1/(np.sqrt(2*pi)))*e**(-x**2/2) for x in X] 

########## End ##########

#以下代码用于打印结果
for i in range(len(X)):
    if round(X[i],2)==-0.0:
        X[i]=0

#以下代码用于绘制图形
plt.plot(X,Y,'bo-')
plt.grid('on')
plt.axis([-3, 3, 0, 0.4])
plt.show()
plt.savefig( 'src/step6/student/pic.png' )
plt.close()
#%%
delx=(b-a)/20
X=[]
for i in range(21):
    X.append(a+i*delx)
#%%
class s:
    def solve(self, v0):
        """
        :type v0: List[int]
        :rtype: None
        """
        #请在此按照“编程要求”填写代码
        import numpy as np
        from matplotlib import pyplot as plt
        g=9.81
        for v in v0:
            t=np.linspace(0,2*v/g,50)
            y=v*t-1/2*g*t**2
            plt.plot(t,y)
        
        plt.ylabel('height(m)')
        plt.xlabel('time(s)')
        plt.axis([0,max(t),0,max(y)*1.1])
'''无参数
此时函数可以返回一个形如(xmin, xmax, ymin, ymax)的元组，表示当前图像显示的范围，从左到右依次表示x轴最小值、x轴最大值、y轴最小值、y轴最大值。

列表
此时我们需要给出一个形如[xmin, xmax, ymin, ymax]的列表，各个字段的含义同前面所介绍，执行该函数后，可将图形的x轴坐标范围调至区间[xmin, xmax]，将图形的y轴坐标范围调至区间[ymin, ymax]。'''                
   #%%
import numpy as np
from matplotlib import pyplot as plt
with open(file) as f:
    holelist=f.read()
    hole_list=holelist.split()
    x=np.array(list(map(float,hole_list[0:len(hole_list):2])))
    y=np.array(list(map(float,hole_list[1:len(hole_list):2])))
    print(sum(y)/len(y),max(y),min(y))
    plt.plot(x,y)
    plt.show()
#%%
class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        a = [[-heights[i], names[i]] for i in range(len(names))]
        a.sort()
        return [i[1] for i in a
#%%

def solve(f, a, b, n):
    """
    :type f, a, b, n : str, float, float, float
    :rtype: None
    """
    #请在此按照“编程要求”填写代码
    #********** Begin *********#
    with open('step1/o.txt','w') as file:
        delx=(b-a)/(n-1)
        for i in range(n):
            x=a+i*delx
            y=eval(f.replace('x',str(x)))
            file.write(f'{x:.6f}\t{y:.6f}\n')
            

        ##********** End **********#
        #f='x+1', a=-5, b=5, n=5
#%%
file.readlines()###输出是逐行分割的列表
#%%
import numpy as np
from matplotlib import pyplot as plt
x=np.array([1,2,3,4,5])
y=np.array([2,3,4,5,6])
plt.scatter(x,y,cmap='red')
plt.show()
#%%
import numpy as np
a=np.zeros((2,2,2))
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
a1=np.zeros((2,2,2),dtype=int)
print(a1.dtype)
b=np.array([[2,3,4],[5,6,7]])
print(b[1,2])
print(b[1,:])
print (b[1,1:2])
b[1,:]=[8,9,10]#####把第二行改成[8,9,10]
print(b)
#%%
import matplotlib.pyplot as plt
from math import sin, cos, radians

x = range(0, 360)
y1 = [sin(radians(e)) for e in x]
y2 = [cos(radians(e)) for e in x]

plt.plot(x, y1, 'b-')
plt.plot(x, y2, 'r--')
# plt.legend(['sin(x)', 'cos(x)'])#缺省在右上角，会遮挡曲线
plt.legend(['sin(x)', 'cos(x)'], loc='upper center')    
					#设置图例（上部居中）
plt.xlabel('x') 	    #设置x轴文字标记
plt.ylabel('sin/cos')   #设置y轴文字标记
plt.axis([0, 360, -1.0, 1.0]) #设置坐标范围
plt.grid('on') #显示网格
plt.show()
#%%
import numpy as np
a=np.ones((2,2))
b=np.eye(2)
print(b)
print(a+b)
print(a*2)
print((a*2)*(b*3))#每一项逐项执行，不是矩阵乘法
print(b/(a*2))
print(a**2)
print(a.sum())

c=a##c是a的别名（指向同一个变量）
c=a.copy()#c是a的拷贝
#%%

a=['666','333','444','222']
a.sort()
print(', '.join(a))
#%%
import numpy as np
import pandas as pd
def f(x,y):
    return x+2*y
x=np.arange(0,2.5,0.5)
y=np.arange(-1,2.5,0.5)
X,Y=np.meshgrid(x,y)
z=f(X,Y)
df=pd.DataFrame(z,columns=x,index=y)
print(df)
#%%
import numpy as np
xmax=2
xmin=0;nx=4;ymin=-1;ymax=2;ny=3
       
x_step = (xmax - xmin) / nx
y_step = (ymax - ymin) / ny

    # 生成 x 和 y 的值
x_values = np.arange(xmin, xmax + x_step, x_step)
y_values = np.arange(ymax, ymin - y_step, -y_step)

    # 初始化一个二维数组来存储函数值
table = np.zeros((len(y_values), len(x_values)))

    # 计算并填充函数值
for i, y in enumerate(y_values):
    for j, x in enumerate(x_values):
        table[i][j] = f(x, y)
print(table)
#%%
import matplotlib.pyplot as plt
plt.figure(1)  # 创建一个图形，编号为1
plt.plot([1, 2, 3])
plt.figure(2)  # 创建另一个图形，编号为2
plt.plot([4, 5, 6])
plt.show()  # 显示所有图形
#在上面的例子中，plt.figure() 用于开始一个新的图形，这样每个 plt.plot() 调用都会绘制到不同的图形上。
#如果不使用 plt.figure()，所有的绘图命令都会作用于当前的图形上，这可能会导致绘图混乱，特别是当你想要在同一脚本中生成多个图形时。
#%%
with open(file,'r') as file:
    lines=file.readlines()
    for line in lines:
        if line and not line.startswith('#') and not line.startswith('\n'):
            part=line.split()
            temp.append(int(part[0]))
            deg.append(float(part[1]))
#%%
import numpy as np
from matplotlib import pyplot as plt
x = [-1, 0, 1]
y = [-1, 0, 1]
#寻找一个1阶多项式尽可能的拟合数据(x, y)
p = np.polyfit(x, y, 1)
print(p)
f = np.poly1d([1, 2, 3])
#使用numpy.ploy1d的格式输出多项式
print(f)
#计算多项式3^2 + 2*3 + 3的值
print(f(3))
g=np.poly1d(np.polyfit(x,y,1))
print(g)
#%%
import copy
print(help(copy.deepcopy))
'''
浅拷贝和深拷贝的区别：
浅拷贝：只复制对象地址，新旧对象共享同一块内存
深拷贝：创造一个一模一样的对象
'''
#%%
import numpy as np
np.array('i',[1,2,3])#i表示数据类型int f表示float，以此类推
#%%
import numpy as np
from matplotlib import pyplot as plt
def H(x):
    return(0 if x<0 else 1)
#if语句对NP.ARRAY执行之后返回的是一个类似[true,false...]的布尔值列表
#若想对np.array实行类似操作要用
''''
def H(x):
    return where(x>0,0,1)
''''
H_vec=np.vectorize((H))#自动向量化

x=np.arange(-3,3,0.01)
y=H_vec(x)
plt.plot(x,y)
plt.show()
#%%
import numpy as np

x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 30, 40])
condition = np.array([True, False, True, False])

result = np.where(condition, x, y)

print(result)  # 输出 [ 1 20  3 40]
#%% 
import numpy as np
from matplotlib import pyplot as plt
x_str='	 	2024.3	2024.2	2024.1 	2023.4	2023.3	2023.2'
y_str='332909.8	320536.5	296299.5	347890.1	319976.3	308292.6'
x_list=x_str.split()
y_list=list(map(float,y_str.split()))
plt.bar(x_list,y_list)
plt.ylim(0)
#%%
import matplotlib.pyplot as plt

# 数据
categories = ['A', 'B', 'C', 'D']
values = [4, 7, 1, 8]
colors = ['red', 'blue', 'green', 'purple']  # 自定义柱子颜色

# 创建柱状图，指定颜色
plt.bar(categories, values, color=colors)

# 添加标题和标签
plt.title('自定义柱状图')
plt.xlabel('类别')
plt.ylabel('值')

# 添加网格线
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 调整y轴的范围
plt.ylim(0, 10)

# 显示图表
plt.show()
#%%
import matplotlib.pyplot as plt

# 假设我们有一个简单的柱状图
plt.bar(['A', 'B', 'C', 'D'], [10, 20, 15, 30])

# 设置x轴刻度位置和标签
plt.xticks(ticks=[0, 1, 2, 3], labels=['Alpha', 'Beta', 'Gamma', 'Delta'])

plt.show()
#%%
class Solution:
    def solve(self, file):
        """
        :type file: str
        :rtype: None
        """
        #请在此按照“编程要求”填写代码
        #********** Begin *********#
        import numpy as np
        import matplotlib.pyplot as plt

        f = open(file, 'r', encoding="UTF-8")
        for i in range(4):
            f.readline()

        tem = []
        den = []

        for i in range(9):
            row = f.readline()
            row = row.split()

            tem.append(float(row[0]))
            den.append(float(row[1]))
            
        plt.plot(tem, den, label="data")

        fit1 = np.polyfit(tem, den, 1)
        fit2 = np.polyfit(tem, den, 2)
        f1 = np.poly1d(fit1)
        f2 = np.poly1d(fit2)
        tem = np.array(tem)
        den1 = f1(tem)
        den2 = f2(tem)

        plt.plot(tem, den1, label = "degree 1")
        plt.plot(tem, den2, label = "degree 2")
        plt.legend()
        print(f1)
        print(f2)
        plt.show()
        ##********** End **********#
        plt.savefig("step4/stu_img/student.png")
#%%
valid_string=file.readlines().strip().split(',')

#%%
import numpy as np

# 系数矩阵 A
A = np.array([[3, 1], [1, 2]])
# 常数向量 b
b = np.array([9, 8])

# 求解 Ax = b
x = np.linalg.solve(A, b)
print(x)
#%%
import numpy as np

# 矩阵 A
A = np.array([[1, 2], [3, 4]])

# 计算 A 的逆矩阵
A_inv = np.linalg.inv(A)
print(A_inv)
#%%
import numpy as np

# 矩阵 A
A = np.array([[1, 2], [3, 4]])

# 计算 A 的行列式
det_A = np.linalg.det(A)
print(det_A)
#%%
import numpy as np

# 矩阵 A
A = np.array([[4, -2], [1, 1]])

# 计算 A 的特征值和特征向量
eigenvalues, eigenvectors = np.linalg.eig(A)
print("特征值:", eigenvalues)
print("特征向量:\n", eigenvectors)
#%%
import numpy as np
from numpy.linalg import det

def eqsolver(eqs):
    # 确保输入是一个二维数组
    eqs = np.array(eqs)
    n = eqs.shape[0]  # 方程的数量，也是系数矩阵的维度
    
    # 分离系数矩阵 A 和常数向量 b
    A = eqs[:, :-1]  # 取所有行，除了最后一列
    b = eqs[:, -1]   # 取最后一列作为常数向量
    
    # 计算系数矩阵 A 的行列式
    det_A = det(A)
    
    # 检查行列式是否为零（即矩阵是否奇异）
    if det_A == 0:
        raise ValueError("系数矩阵是奇异的，无法用克拉默法则求解。")
    
    # 使用克拉默法则求解每个变量
    ans = []
    for k in range(n):
        # 构建 Ak，将 A 的第 k 列替换为 b
        Ak = A.copy()
        Ak[:, k] = b
        # 计算 Ak 的行列式并除以 A 的行列式
        det_Ak = det(Ak)
        ans.append(det_Ak / det_A)
    
    return np.array(ans)

# 示例使用
eqs = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 10]  # 注意：这个方程组实际上是奇异的，但这里只是为了演示
])
# 由于示例中的方程组是奇异的，我们需要添加一个常数项列来使其完整
eqs = np.hstack([eqs, np.array([9, 12, 14]).reshape(-1, 1)])

try:
    solution = eqsolver(eqs)
    print("解:", solution)
except ValueError as e:
    print(e)


#%%
import matplotlib

import matplotlib.pyplot as plt
import numpy as np


xstring = '2015 2014 2013 2012 2011     \
           2010 2009 2008 2007 2006     \
           2005 2004 2003 2002 2001    2000' #x轴标签

n = 6
ystring = ['']*n #y轴对应的6组数据
ystring[0] = '6793    6324    6237    5790.99    5357.1    5032    4681    3800    3863.9    3366.79    3167.66    2778    2359    2250    2170    2112'
ystring[1] = '6473    5933    5850    5429.93    4993.17    4725    4459    3576    3645.18    3119.25    2936.96    2608    2197    2092    2017    1948'
ystring[2] = '15157    12965    12591    11460.19    10993.92    10934    9662    7801    7471.25    6584.93    5833.95    5576    4145    4154    4348    4288'
ystring[3] = '12914    11826    12997    12306.41    12327.28    11406    10608    8378    8667.02    8052.78    6922.52    5744    4196    4336    4588    4751'
ystring[4] = '9566    9817    9777    9020.91    8488.21    7747    6871    5886    5773.83    5246.62    5021.75    3884    3675.14    3488.57    3273.53    3260.38'
ystring[5] = '4845    5177    4907    4305.73    4182.11    4099    3671    3219    3351.44    3131.31    2829.35    2235    2240.74    1918.83    2033.08    1864.37'

labels = ['Commercial housing', 'Residential commercial housing',
          'high-end apartments', 'Office Building', 'Business housing', 'Others'] #图例标签
colors = ['#ff7f50', '#87cefa', '#DA70D6', '#32CD32', '#6495ED', '#FF69B4'] #指定颜色


#  请在此添加实现代码  #
# ********** Begin *********#
width=0.8
start_position=np.arange(1,92,6)
x_list=xstring.split()

for i in range(0,6):
    y_list=[float(y) for y in ystring[i].split()]
    plt.bar(start_position + i * width,y_list,width=width,color=colors[i],label=labels[i])                    


plt.xlim(-1,98)
plt.ylim(1450,15300)
plt.xticks(start_position,x_list,rotation=45)
plt.legend(loc='upper left')
plt.title('Selling Prices of Six Types of Housing')
plt.xlabel('年价')
plt.ylabel('价格')
plt.show()
#%%

from matplotlib import pyplot as plt



#  请在此添加实现代码  #
# ********** Begin *********#
data_list = [2052380, 11315444, 20435242, 7456627, 3014264, 1972395, 185028]
explode=(0,0,0.1,0,0,0,0)
label=['none', 'primary', 'junior', 'senior', 'specialties', 'bachelor', 'master']
color=['red','orange','yellow','green','purple','blue','black']
plt.pie(data_list,explode=explode,labels=label,colors=color,shadow=True)
plt.axis('equal')
plt.show()
#%%
import matplotlib


import matplotlib.pyplot as plt
import numpy as np

labels = ['none', 'primary', 'junior', 'senior', 'specialties', 'bachelor', 'master'] # 标签
womenCount = np.array([2052380, 11315444, 20435242, 7456627, 3014264, 1972395, 185028])
birthMen = np.array([2795259, 12698141, 13982478, 2887164, 903910, 432333, 35915])
birthWomen = np.array([2417485, 11000637, 11897674, 2493829, 786862, 385718, 32270])
liveMen =np.array([2717613, 12477914, 13847346, 2863706, 897607, 429809, 35704])
liveWomen = np.array([2362007, 10854232, 11815939, 2480362, 783225, 384158, 32136])
zeros1=np.zeros([7])
zeros2=np.zeros([7])
zeros1[:]=1-sum(liveMen+liveWomen)/sum(birthWomen+birthMen)
zeros2[:]=sum(birthMen+birthWomen)/sum(womenCount)
#  请在此添加实现代码  #
# ********** Begin *********#

plt.figure(figsize=[20,8])
plt.subplot(1,2,1)
plt.plot(labels,(liveWomen+liveMen)/womenCount,'r',label="The number of child born in certain educational level")
plt.plot(labels,zeros2,'k--',label='Average child-born per child-bearing-age woman')
plt.legend()
plt.title('The Influence of Education level on Fertility Rate')
plt.subplot(1,2,2)
plt.bar(labels,1-(liveMen+liveWomen)/(birthMen+birthWomen),label="Survival rate of children in certain educational level")
plt.plot(labels,1-(liveMen+liveWomen)/(birthMen+birthWomen),'r')
plt.plot(labels,zeros1,'k--',label='Average')
plt.legend()
plt.title("The Impact of Mothers' Educational Levels on the Survival Rate of Children")
plt.show()
#%%


#%%
import matplotlib as plt
from mpl_toolkits.basemap import Basemap

import urllib.request as req
# 构建地图：
ma = Basemap(projection='robin', lon_0=0, resolution='c')    
                                      #设定了投影方法，球形的地球表面投影到平面地图

# 绘制地图（元素）：
ma.drawcoastlines(linewidth=0.25)               #绘制海岸线
ma.drawcountries(linewidth=0.25)                #绘制国界线
ma.drawmapboundary(fill_color=(0.8, 0.95, 1.0)) #画出地图边界，并填充背景（海洋）
ma.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0)
                                                 #填充大陆
plt.show()




url='http://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.csv'
stream=req.urlopen(url)
data=stream.read()#返回二进制01，需要decode

#print(data[:25].decode("ascii"))

lines=data.decode('ascii',errors='ignore').split('\n')[1:-1]
n=len(lines)
time=['']*n
lat=[0]*n
lon=[0]*n
meg=[0]*n
for i in range(len(lines)):
    time[i],lat[i],lon[i],depth,meg[i]=lines[i].split(',')[0:0+5]
latitude=[float(e) for e in lat]
longtitude=[float(e) for e in lon]
'''time.reverse();latitude.reverse();longtitude.reverse();meg.reverse()'''
for x in range(10):
    print(time[x],latitude[x],longtitude[x],meg[x])
    
AAAAAAA#%%
with open('4.5_month.csv',encoding='gbk',errors='ignore') as f:
    lines=data.readlines()
    

lines=data.decode('ascii',errors='ignore').split('\n')[1:-1]
n=len(lines)
time=['']*n
lat=[0]*n
lon=[0]*n
meg=[0]*n
for i in range(len(lines)):
    time[i],lat[i],lon[i],depth,meg[i]=lines[i].split(',')[0:0+5]
latitude=[float(e) for e in lat]
longtitude=[float(e) for e in lon]
'''time.reverse();latitude.reverse();longtitude.reverse();meg.reverse()'''
for x in range(10):
    print(time[x],latitude[x],longtitude[x],meg[x])

#%%
with open('C:/Users/Lenovo/Desktop/countries.txt','r') as f:
    lines=f.readlines()[1:]
    n=len(lines)
    lat=[0]*n
    lon=[0]*n
    for i in range(n):   
        lat[i]=float(lines[i].split(',')[2].strip('('))
        lon[i]=float(lines[i].split(',')[3].strip(')\n'))
    print(lat,lon)
    #%%
from matplotlib import pyplot as plt
from mpl_toolkits.basemap import Basemap
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
ma = Basemap(projection='robin', lon_0=0, resolution='c')    
                                      #设定了投影方法，球形的地球表面投影到平面地图

# 绘制地图（元素）：
ma.drawcoastlines(linewidth=0.25)               #绘制海岸线
ma.drawcountries(linewidth=0.25)                #绘制国界线
ma.drawmapboundary(fill_color=(0.8, 0.95, 1.0)) #画出地图边界，并填充背景（海洋）
ma.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0)
                                                 #填充大陆
with open('C:/Users/Lenovo/Desktop/countries.txt','r') as f:
    lines=f.readlines()
    #latitude:纬度
    #longtitude:经度
    for line in lines[1:]:
        lat=(float(line.split(',')[2].strip('(')))
        lon=(float(line.split(',')[3].strip(')\n')))
        name=(line.split(',')[1])
        longitude,latitude=ma(lon,lat)           #需要用ma‘地图名称’(lon,lat)来将数据转化入地图，也是先经后玮！
        plt.scatter(longitude,latitude,s=20)     #绘图时先经后纬
        plt.text(longitude,latitude,name,fontsize=6,color='k')
    
    plt.show()
#%%
from matplotlib import pyplot as plt
from mpl_toolkits.basemap import Basemap
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
ma = Basemap(projection='robin', lon_0=180, resolution='c')   
ma.drawcoastlines(linewidth=0.25)               #绘制海岸线
ma.drawcountries(linewidth=0.25)                #绘制国界线
ma.drawmapboundary(fill_color=(0.8, 0.95, 1.0)) #画出地图边界，并填充背景（海洋）
ma.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0)
with open('C:/Users/Lenovo/Desktop/4.5_month.csv','r',errors='ignore') as file:
    file.readline()
    for _ in range(100):
        line=file.readline().strip().split(',')
        file.readline()
        latitude=float(line[1])
        longitude=float(line[2])
        meg=float(line[4])
        lon,lat=ma(longitude,latitude)
        plt.scatter(lon,lat,s=meg**3,color='r')
from matplotlib.animation import FuncAnimation
def update(frame):   #frame可视为时间参数，可用于索引
    x, y = map(longitude[frame%N], latitude[frame%N])
    map.scatter(x, y, s = 40, marker='o', color='r')  # 实心红点

ani = FuncAnimation(fig, update, interval=100)  # 更新频率单位是千分之一秒    
plt.show()
#%%
from matplotlib.animation import FuncAnimation
def update(frame):   #frame可视为时间参数，可用于索引
    x, y = map(longitude[frame%N], latitude[frame%N])
    map.scatter(x, y, s = 40, marker='o', color='r')  # 实心红点

ani = FuncAnimation(fig, update, interval=100)  # 更新频率单位是千分之一秒    
plt.show()
#%%
from matplotlib.animation import FuncAnimation
scat = map.scatter(0,0,s=0,marker='o',color='r')  # 初始点位置设为原点，大小取0（即不可见）

def update(frame):
    x, y = map(longitude[frame%N], latitude[frame%N])  # 将经纬度转换为图像中的位置
    # 修改地震发生点位置和点大小：
    scat.set(sizes=[80], offsets=[x, y])

animation = FuncAnimation(fig, update, interval=100)  # 更新时间为100个千分之一秒 
plt.show()
#单点重复改变位置
#%%
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib import pyplot as plt
from mpl_toolkits.basemap import Basemap
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
ma = Basemap(projection='robin', lon_0=180, resolution='c')   
ma.drawcoastlines(linewidth=0.25)               #绘制海岸线
ma.drawcountries(linewidth=0.25)                #绘制国界线
ma.drawmapboundary(fill_color=(0.8, 0.95, 1.0)) #画出地图边界，并填充背景（海洋）
pointlimit = 20  # 图中同时最大允许显示的地震次数，相当于缓存的可见点数
# 经度、纬度、地震强度、点大小的缓冲区：
points = np.zeros(4*pointlimit, dtype=float).reshape(pointlimit, 4) 
maxsize = 300   # 点大小的最大值，累加超过后从头开始
sizestep = 30   # 点大小一次增加的值
# 颜色的缓冲区：
colors = [[0,0,1,1], [1,0,0,1]] # 两种颜色，前一种表示5.5级及以下，后一种表示5.5级以上
pointcolors = np.zeros(8*pointlimit, dtype=float).reshape(pointlimit, 2, 4) #edgecolor, facecolor

with open('C:/Users/Lenovo/Desktop/4.5_month.csv','r',errors='ignore') as f:
    lines=f.readlines()[1:-1]
    #latitude:纬度
    #longtitude:经度
    N=len(lines)
    latitude=[0]*N
    longitude=[0]*N
    magnitude=[0]*N
    for i in range(N):
        latitude[i]=float(lines[i].split(',')[1])
        longitude[i]=float(lines[i].split(',')[2])
        magnitude[i]=float(lines[i].split(',')[4])

    
    
fig= plt.figure(figsize = [12, 6])
# 动画更新函数：
def update(frame):
    
    recordindex = frame%N   # 计算整体数据集中当前处理行数的下标值，处理完之后从头开始
    pointindex = frame%pointlimit # 计算缓存可见点的下标值，满了后从头开始
    # 所有点的大小均增加一个步长sizeStep
    points[:, 3] = [((size+sizestep)%maxsize if size>0 else 0) for size in points[:, 3]]

    # 将整体数据集中当前处理数据放入缓存（points）
    points[pointindex, 0], points[pointindex, 1] = map(longitude[recordindex], latitude[recordindex])
    points[pointindex, 2] = magnitude[recordindex]  # 地震强度
    points[pointindex, 3] = 20  # 点大小初始化
    pointcolors[pointindex,0,:]=(colors[0] if points[pointindex, 2] < 5.5 else colors[1])# edgecolor
    pointcolors[pointindex,1,:]=pointcolors[pointindex, 0, :]*(1,1,1,0.25) # facecolor    

    # 修改散点图的点大小、位置、颜色：
    scat.set(sizes=points[:, 3], offsets=zip(points[:, 0],points[:, 1]))
    scat.set(edgecolor=pointcolors[:, 0, :], facecolor=pointcolors[:, 1, :])
ani=FuncAnimation(fig,update,interval=10)
plt.show()

#%%
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib import pyplot as plt
fig=plt.figure()
ax = fig.add_subplot(111)
x=np.arange(0,1000)
y=np.sin(x)
def update(frames):
    ax.plot(x[0:frames],y[0:frames])
ami=FuncAnimation(fig,update,frames=len(x),interval=100)
plt.show()
#%%
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime

# 假设我们有一组日期和对应的数据
dates = ["2014-01-01", "2014-02-01", "2014-03-01", "2014-04-01"]
data = [10, 20, 15, 30]

# 将日期字符串转换为datetime对象
date_objects = [datetime.datetime.strptime(date_str, "%Y-%m-%d") for date_str in dates]

# 创建一个图形和一个子图
fig, ax = plt.subplots()

# 绘制数据，x轴为日期对象
ax.plot(date_objects, data, marker='o')

# 设置x轴为日期格式，并旋转日期标签以避免重叠
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
ax.xaxis.set_major_locator(mdates.MonthLocator())  # 可选：设置主要刻度为每月
fig.autofmt_xdate()  # 自动旋转日期标签

# 显示图形
plt.show()  
#%%
import copy
def put_or_not(n,list1:list):
    list3=copy.deepcopy(list1)
    list2=copy.deepcopy(list1)
    for item in list2:
        item.append(n)
    return list3+list2
def powerset(input_set):
    result = [[]]
    # 在此处实现你的方法
    for i in input_set:
        result=put_or_not(i,result)
    return result

        
        

    
    

# 测试用例
print(powerset([1, 2, 3]))  # 示例输出: [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
print(powerset([0]))        # 示例输出: [[], [0]]
print(powerset([]))         # 示例输出: [[]]


    
        
        
        
        
    





















































        
       
    
    
    



    
    
    


































             