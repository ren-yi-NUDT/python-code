from typing import Counter, List


class Solution:
    def random_number(self, length=10):
        import random
        nums=[]
        for i in range(length):
            nums.append(random.randint(0,10))
        return nums



    def mostFrequentEven(self, nums: List[int]) -> int:
        '''
        return rfft input-output of given data
        '''
        question='''Q:'Given an integer array nums, return the most frequent even element.\nIf there is a tie, return the smallest one.\nIf there is no such element, return -1.'\n'''
        data='''The given array is {}\n'''.format(nums)
        instruction='''Follow the given rule to solve the question.\nrule:'''
        rule='''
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
        input=question+data+instruction+rule

        ans = -1
        cnt = Counter()
        initialize='''
1.Initialize ans,cnt,nums
```
ans=-1
cnt=Counter()
nums={0}
```
2.Main loops
'''
        output=question+initialize.format(nums)
        iteration_2_1_enter='''
2.1 One iteration
```
while nums:
```
nums={0}
True
enter
'''
        iteration_2_1__do_not_enter='''
2.1 One iteration
```
while nums:
```
nums={0}
False
do not enter

So the answer is {1}
'''
        IF_statement_1_enter='''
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
        IF_statement_1_do_not_enter='''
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
        IF_statement_2_if='''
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
        IF_statement_2_elif='''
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
        IF_statement_2_else='''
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
        IF_statement_3_enter='''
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
        IF_statement_3_do_not_enter='''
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

        while nums:
            output+=iteration_2_1_enter.format(nums)
            x=nums.pop(0)
            if x % 2==0:  
                cnt[x] += 1
                output+=IF_statement_1_enter.format(x,cnt[x],cnt[x]-1)
                if cnt[x] > cnt[ans]: 
                    output+=IF_statement_2_if.format(cnt[x],cnt[ans],x)
                    ans = x  
                elif cnt[x] == cnt[ans]:
                    output+=IF_statement_2_elif.format(cnt[x],cnt[ans])

                    if x < ans: 
                        output+=IF_statement_3_enter.format(x,ans)
                        ans=x
                    else:
                        output+=IF_statement_3_do_not_enter.format(x,ans)
                        pass

                else:
                    output+=IF_statement_2_else.format(cnt[x],cnt[ans])
                    pass
            else:
                output+=IF_statement_1_do_not_enter.format(x)
                pass
        output+=iteration_2_1__do_not_enter.format(nums,ans)

        return {"input":input,
                "output":output}
    
#test code
if __name__ == '__main__':
    solution = Solution()
    nums=solution.random_number()
    print(solution.mostFrequentEven(nums)['output'])