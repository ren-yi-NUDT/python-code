# -*- coding: cp936 -*-
"""
题目：一个整数，它加上100后是一个完全平方数，再加上
168又是一个完全平方数，请问该数是多少？

请编写程序实现输出不超过2千并且符合条件的所有整数。
"""
from math import sqrt
found = []

# 将符合条件的整数一个一个添加到found列表中：
for num in range(1, 2000):
      if sqrt((num+100))%1==0 and sqrt((num+100+168))%1==0:
            found.append(num)



print("符合条件的数有", len(found), '个：')
for num in found:
      print(num)
