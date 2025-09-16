# -*- coding: cp936 -*-
"""
题目：某个公司采用公用电话传递数据，数据是四位的整数，
在传递过程中是加密的,加密规则如下:每位数字都加上5,
然后用这个和除以10的余数代替该数字,再将第一位和第四
位交换，第二位和第三位交换。
例如:1234加密后是9876。

请编写函数encode(num)实现上述功能，并测试你所编写的
函数功能。
"""

def encode(num)->int:
      digits = [0]*4  # 存储4位数字
      temp1=0
      temp2=0
      if 1000<=num<=9999:
            # 提取四位数的每一位
            num1=num//1000
            num2=num%1000//100
            num3=num%100//10
            num4=num%10


            # 每位数字加5后模10
            num1=(num1+5)%10
            num2=(num2+5)%10
            num3=(num3+5)%10
            num4=(num4+5)%10


            # 第一位和第四位交换
            # 第二位和第三位交换
            
            
            # 重复改列表没有必要，直接用中间变量进行实现
            




            # 四位数字重新转换为整数
            digits[0]=str(num4)
            digits[1]=str(num3)
            digits[2]=str(num2)
            digits[3]=str(num1)
            result=int(''.join(digits))
      else:
            result = None
      return result

def test_encode():
      num = 1234
      print(num, '\t(加密后)-->', encode(num))
      print('正确答案参考:1234加密后是9876。')

      """
      num = int(input('请输入一个四位数：'))
      print(num, '\t(加密后)-->', encode(num))
      """

      """
      nums = [1000, 1987, 3650, 5001, 6789, 9999, -1000, 20, 655, 12000]
      for num in nums:
            print(num, '\t(加密后)-->', encode(num))
      """

test_encode()      
