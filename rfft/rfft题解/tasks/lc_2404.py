import random
from typing import Counter, List


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 2404 # 题目编号
        self.name = 'Most Frequent Even Element'
        self.description = 'Find out the most frequent even element in the given array.'
        self.url='https://leetcode.com/problems/most-frequent-even-element/description/'
        self.question='''Q:'Given an integer array nums, return the most frequent even element.\nIf there is a tie, return the smallest one.\nIf there is no such element, return -1.'\n'''
        self.data='''The given array is {}\n'''
        self.instruction='''Follow the given rule to solve the question.\nrule:'''
        self.rule='''
def mostFrequentEven(self, nums: List[int]) -> int:
    ans = -1
    cnt = Counter()
    while nums:
        x=nums.pop(0)
        if x % 2==0:
            cnt[x] += 1
            if cnt[x] > cnt[ans]:
                ans = x  
            elif cnt[x] == cnt[ans]:
                if x < ans:
                    ans=x
                else:
                    pass
            else:
                pass
        else:
            pass
    return ans
'''
        self.initialize='''
1.Initialize ans,cnt,nums
```
ans=-1
cnt=Counter()
nums={0}
```
2.Main loops
'''
        
        self.iteration_2_1_enter='''
2.1 One iteration
```
while nums:
```
nums={0}
True
enter
'''
        self.iteration_2_1__do_not_enter='''
2.1 One iteration
```
while nums:
```
nums={0}
False
do not enter

So the answer is {1}
'''
        self.IF_statement_1_enter='''
IF_statement_1
```
x=nums.pop(0)
```
x={0}
```
if x % 2==0:
```
x={0}
{0} % 2==0
enter
```
cnt[x] += 1
```
cnt[x]={2}+1={1}
'''
        self.IF_statement_1_do_not_enter='''
IF_statement_1
```
x=nums.pop(0)
```
x={0}
```
if x % 2==0:
```
x={0}
{0} % 2==0
do not enter
```
else:
    pass
'''
        self.IF_statement_2_if='''
IF_statement_2
```
if cnt[x] > cnt[ans]:
```
cnt[x]={0}
cnt[ans]={1}
cnt[x] > cnt[ans]
enter
```
ans = x
```
ans={2}
'''
        self.IF_statement_2_elif='''
IF_statement_2
```
if cnt[x] > cnt[ans]:
```
cnt[x]={0}
cnt[ans]={1}
cnt[x] = cnt[ans]
do not enter
```
elif cnt[x] == cnt[ans]:
```
cnt[x]={0}
cnt[ans]={1}
cnt[x] == cnt[ans]
enter
'''
        self.IF_statement_2_else='''
IF_statement_2
```
if cnt[x] > cnt[ans]:
```
cnt[x]={0}
cnt[ans]={1}
cnt[x] <= cnt[ans]
do not enter
```
elif cnt[x] == cnt[ans]:
```
cnt[x]={0}
cnt[ans]={1}
cnt[x] != cnt[ans]
do not enter
```
else:
    pass
```
'''
        self.IF_statement_3_enter='''
IF_statement_3
```
if x<ans:
```
x={0}
ans={1}
x < ans
enter
```
ans=x
```
ans={0}
'''
        self.IF_statement_3_do_not_enter='''
IF_statement_3
```
if x<ans:
```
x={0}
ans={1}
x >= ans
do not enter
```
else:
    pass
'''
    def gen_data_from_len(self,length)->list:
        '''
        return datapoint of given length
        '''
        nums=[]
        for i in range(length):
            nums.append(random.randint(1,10))
        return nums
    def rfft_IO(self, nums: List) -> int:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(nums)+self.instruction+self.rule
        ans = -1
        cnt = Counter()
        output=self.question+self.initialize.format(nums)
        while nums:
            output+=self.iteration_2_1_enter.format(nums)
            x=nums.pop(0)
            if x % 2==0:  
                cnt[x] += 1
                output+=self.IF_statement_1_enter.format(x,cnt[x],cnt[x]-1)
                if cnt[x] > cnt[ans]: 
                    output+=self.IF_statement_2_if.format(cnt[x],cnt[ans],x)
                    ans = x  
                elif cnt[x] == cnt[ans]:
                    output+=self.IF_statement_2_elif.format(cnt[x],cnt[ans])

                    if x < ans: 
                        output+=self.IF_statement_3_enter.format(x,ans)
                        ans=x
                    else:
                        output+=self.IF_statement_3_do_not_enter.format(x,ans)
                        pass

                else:
                    output+=self.IF_statement_2_else.format(cnt[x],cnt[ans])
                    pass
            else:
                output+=self.IF_statement_1_do_not_enter.format(x)
                pass
        output+=self.iteration_2_1__do_not_enter.format(nums,ans)

        return {"input":input,
                "output":output,
                "answer":nums}