# -*- coding: cp936 -*-
"""
题目：请编写函数sort(numList)，该函数根据传递过来的
numList整数列表（list），返回从小到大排好序的列表。
比如：sort([12, 7, 2, 6, 10, 20, 18])的返回结果为：
[2, 6, 7, 10, 12, 18, 20]
"""

def sort(numList):
    #方法1：sort
    
    #方法2:手搓冒泡(优化版)
    for i in range(len(numList)):
        flag=False
        for j in range(len(numList)-i-1):
            if numList[j]>numList[j+1]:
                numList[j],numList[j+1]=numList[j+1],numList[j]
                flag=True
        if not flag:
            break
    return numList
#大泡泡冒，小泡泡留
'''
#方法3：归并(这个样本太小，归并不划算)
def sort1(numlist): 
    if len(numlist) <= 1:
        return numlist
    else:
        mid=len(numlist)//2   
        left=sort1(numlist[:mid])
        right=sort1(numlist[mid:])  #并行(分而治之)，递归调用
        #print(left,right)
        return merge(left,right)
def merge(left,right):
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result+=left[i:]
    result+=right[j:]
    return result
'''
'''
#方法4:快速排序
def sort2(numlist):
    if len(numlist)<=1:
        return numlist
    else:
        pivot=numlist[0]
        left=[x for x in numlist[1:] if x<pivot]
        right=[x for x in numlist[1:] if x>=pivot]
        return sort2(left)+[pivot]+sort2(right)     #先治后分，不额外占空间
'''


    






# 测试用例一：[12, 7, 2, 6, 10, 20, 18]的排序结果
print('正确答案应该是：[2, 6, 7, 10, 12, 18, 20]。')
print('请检查以下结果是否正确：')
print(sort([12, 7, 2, 6, 10, 20, 18]))
