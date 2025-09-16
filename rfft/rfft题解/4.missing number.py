import random
from typing import List
class Solution:
    def random_generate(self):
        nums=[]
        n=random.randint(0,20)
        for i in range(0,n+1):
            nums.append(i)
        t=random.randint(0,n)
        nums.pop(t)


        return nums


    def missingNumber(self, nums: List[int]) -> int:
        #Give an array 'nums' containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.
        '''
        return rfft input-output of given data
        '''
        data="The given array 'num' is {}\n"
        question="Find the missing number in the given array\n"
        instruction= "Follow the given rule to solve the question.\nrule: "
        rule='''
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        k=0
        lenth=len(nums)
        while k<lenth:
            if k!=nums.pop(0):
                return k
            else:
                k+=1
        return k
'''
        input=question+data.format(nums)+instruction+rule
        output="Q:Give an array 'nums' containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array."
        innitialize='''
1.Innitialize nums,k,lenth
```
nums={0}
k=0
lenth=len(nums)
```
lenth={1}
2.Main loops
'''
        iteartion_2_1_enter='''
2.1 one iteration
```
while k<lenth:
```
k={0}<lenth={1}
enter
```
i=nums.pop(0)
```
i={2}
num={3}
'''
        iteartion_2_1_do_not_enter='''
2.1 one iteration
```
while k<lenth:
```
k={0}=lenth={1}
do not enter
```
return k
```
So the answer is {0}
'''
        IF_statement_enter='''
IF_statement
```
if k!=i:
```
k={0} != i={1}
enter

So the answer is {0}
'''
        IF_statement_do_not_enter='''
IF_statement
```
if k!=i:
```
k={0} == i={1}
do not enter
```
else:
    k+=1
```
k={2}
'''
        nums.sort()
        k=0
        lenth=len(nums)
        output+=innitialize.format(nums,lenth)
        while k<lenth:
            i=nums.pop(0)
            output+=iteartion_2_1_enter.format(k,lenth,i,nums)
            if k!=i:
                output+=IF_statement_enter.format(k,i)
                return {"output":output,
                "input":input}
            else:
                output+=IF_statement_do_not_enter.format(k,i,k+1)
                k+=1
        output+=iteartion_2_1_do_not_enter.format(k,lenth)
        answer=k
        return {"output":output,
                "input":input,
                "answer":answer}


#test code
solution=Solution()
ran=solution.random_generate()
print(solution.missingNumber(ran)["output"])