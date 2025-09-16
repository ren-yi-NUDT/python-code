# -*- coding: cp936 -*-
"""
题目:请编写一个函数sumOfFactors(n),该函数返回n的因子和。
比如：调用函数sumOfFactors(12)将返回28（=1+2+3+4+6+12）
"""

# 编写题目中要求的函数：
from math import sqrt,ceil
def sumOfFactors(n):
      if n==1:
            return 1
      else:
            sum1=1+n
            for i in range(2,ceil(sqrt(n))):
                  if n%i==0:
                        sum1+=(i+n//i)
            return sum1
      
        






n = 12
print(n, '的因子和为：', sumOfFactors(n))

numbers = [1, 10, 17, 99, 101, 12923, 100000]
for n in numbers:
      print(n, '的因子和为：', sumOfFactors(n))

