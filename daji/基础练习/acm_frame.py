# -*- coding: cp936 -*-
"""
题目:编写递归函数Acm(m,n)实现如下所示的阿克曼函数，
其中m、n为正整数。例如:Acm(2,1)=5,Acm(3,2)=29。
         / n+1                  (m=0)
         |
Acm(m,n)=| Acm(m-1,1)           (n=0)
         |
         \ Acm(m-1,Acm(m,n-1))  (m>0,n>0)

测试自己的程序是否正确。
"""

def Acm(m, n):
      # 根据题目中的定义编写函数体：
      if m==0:
            return n+1
      elif n==0:
            return Acm(m-1,1)
      else:
            return Acm(m-1,Acm(m,n-1))



      

print('Acm(2, 1)=', Acm(2, 1))
print('参考答案：Acm(2,1)=5。')
print('Acm(3, 2)=', Acm(3, 2))
print('参考答案：Acm(3,2)=29。')
