from typing import List


class Solution:
    def random_generate(self):
        import random
        nums=[]
        for i in range(10):
            nums.append(random.randint(0,10))
        return nums



    def countHillValley(self, nums: List[int]) -> int:
        '''
        return rfft input_output 

        '''
        question='''Q:Figure out that how many hills and valleys are in nums\n'''
        data='''nums={0}\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:'''
        rule='''
def countHillValley(self, nums: List[int]) -> int:
    n=0
    statue=0
    iteration_times=0
    num1=nums.pop(0)
    num2=nums.pop(0)
    lenth=len(nums)
    i=0
    while i <= lenth:
        if num1<num2:
            if statue==-1:
                n+=1
            statue=1
            elif num1>num2:
                if statue==1:
                    n+=1
                statue=-1
            else:
                pass
            i+=1
            if nums:
                num1=num2
                num2=nums.pop(0)
        return n
'''
        input=question+data.format(nums)+instruction+rule
        n=0
        statue=0
        iteration_times=0
        num1=nums.pop(0)
        num2=nums.pop(0)
        lenth=len(nums)
        i=0
        initialize='''
1.Initialize nums,n,statue,iteration_times,num1,num2,lenth,i
```
nums={0}
n=0
statue=0
iteration_times=0
num1={1}
num2={2}
lenth={3}
i=0
```
2.Main loops
'''

        output=initialize.format(nums,num1,num2,lenth)
        iteration_2_1_enter='''
2.1 One iteration
```
while i <= lenth:
```
i={0}
lenth={1}
i<=lenth
enter
'''
        iteration_2_1__do_not_enter='''
2.1 One iteration        
```
while i <= lenth:
```
i={0}
lenth={1}
i>lenth
do not enter

So the answer is {2}
'''

        IF_statement_1_if_if='''
IF_statement_1
```
if num1<num2:
```
num1={0}
num2={1}
num1<num2
enter

IF_statement_2
```
if statue==-1:
```
statue=-1
enter
```
n+=1
```
n={2}
```
statue=1
```
'''
        IF_statement_1_if_else='''
IF_statement_1
```
if num1<num2:
```
num1={0}
num2={1}
num1<num2
enter

IF_statement_2
```
if statue==-1:
```
statue={2}
do not enter   
```
state=1
```
'''
        IF_statement_1_elif_if='''
IF_statement_1
```
if num1<num2:
```
num1={0}
num2={1}
nums1>num2
do not enter
```
elif num1>num2:
```
num1={0}
nums2={1}
num1>num2
enter

IF_statement_2
```
if statue==1:
```
statue=1
enter
```
n+=1
```
n={2}
```
statue=-1
```
'''
        IF_statement_1_elif_else='''
IF_statement_1
```
if num1<num2:
```
num1={0}
num2={1}
nums1>num2
do not enter
```
elif num1>num2:
```
num1={0}
nums2={1}
num1>num2
enter

IF_statement_2
```
if statue==1:
```
statue={2}
do not enter
```
state=-1
```
'''
        IF_statement_1_else='''
IF_statement_1 
```
if num1<num2:
```
num1={0}
num2={1}
num1=num2
do not enter
```
elif num1>num2:
```
num1={0}
num2={1}
num1=num2
do not enter
```
else:
    pass
```
'''
        IF_statement_3_ENTER='''
```
i+=1
```
i={4}+1={0}

IF_statement_3
```
if nums:
```
nums={1}
True
enter
```
num1=num2
```
num1={2}
```
num2=nums.pop(0)
```
num2={3}
'''
        IF_statement_3_do_not_enter='''
```
i+=1
```
i={2}+1={0}

IF_statement_3
```
if nums:
```
nums={1}
False
do not enter

'''
        while i <= lenth:
            output+=iteration_2_1_enter.format(i,lenth)
            if num1<num2:
                if statue==-1:
                    n+=1
                    output+=IF_statement_1_if_if.format(num1,num2,n)
                output+=IF_statement_1_if_else.format(num1,num2,statue)
                statue=1
            elif num1>num2:
                if statue==1:
                    n+=1
                    output+=IF_statement_1_elif_if.format(num1,num2,n)
                output+=IF_statement_1_elif_else.format(num1,num2,statue)
                statue=-1
            else:
                output+=IF_statement_1_else.format(num1,num2)
            i+=1
            if nums:
                num1=num2
                num2=nums.pop(0)
                output+=IF_statement_3_ENTER.format(i,nums,num1,num2,i-1)
            else:
                output+=IF_statement_3_do_not_enter.format(i,nums,i-1)
        output+=iteration_2_1__do_not_enter.format(i,lenth,n)
        return {'input':input,
        'output':output}


#test code
solution=Solution()
nums=solution.random_generate()
print(solution.countHillValley(nums)['output'])
