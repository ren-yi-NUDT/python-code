import random
from typing import List
class Solution:
    def random_gennerate_list(self):
        list_length = random.randint(1, 10)
        random_list = []
        for _ in range(list_length):
            choice = random.randint(1, 3)
            if choice == 1:
                random_list.append(str(random.randint(0, 100)))
            elif choice == 2:
                random_list.append(''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(3, 8))))
            else:
                num = random.randint(0, 100)
                str_part = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(3, 8)))
                random_list.append(f'{str_part}{num}')
        return random_list

        
        
    def maximumValue(self, strs: List[str]) -> int:
        '''The value of an alphanumeric string can be defined as:

            The numeric representation of the string in base 10, if it comprises of digits only.
            The length of the string, otherwise.
            Given an array strs of alphanumeric strings, return the maximum value of any string in strs.'''
        '''
        return rfft input-output of given data
        '''
        question="Q:For strings, its value equals to its lenth. For numbers, its value equals to itself. Now, an list containing strings ans numbers is given.Please work out its biggest value\n"
        data="The given list is {}\n"
        instruction= "Follow the given rule to solve the question.\nrule: "
        rule='''
def maximumValue(self, strs: List[str]) -> int:
    max_now=0
        while strs:
            s=strs.pop(0)
            if s.isdigit():
                s=int(s)
            else:
                s=len(s)
            if s<max_now:
                pass
            else:
                max_now=s
        return max_now
'''
        input=question+data.format(strs)+instruction+rule
        initialize='''
1.Initialize strs,max_now
```
strs={}
max_now=0
```
2.Main loops
'''
        output=initialize.format(strs)
        iteration_2_1_enter='''
2.1 One iteration
```
while strs:
```
strs=True
enter
```
s=strs.pop(0)
```
s={0}
str={1}

'''
        iteration_2_1_do_not_enter='''
2.1 One iteration
```
while strs:
```
strs=False
do not enter

So the answer is {0}
'''
        IF_statement_1_if='''
IF statement 1
```
if s.isdigit():
```
s='{0}'
enter
```
s=int(s)
```
s={0}
'''
        IF_statement_1_else='''
IF statement 1
```
if s.isdigit():
```
s={0}
do not enter
```
else:
    s=len(s)
```
s={1}
'''
        IF_statement_2_if='''
IF statement 2
```
if s<max_now:
```
s={0}
max_now={1}
s < max_now
enter
```
pass
```
'''
        IF_statement_2_else='''
IF statement 2
```
if s<max_now:
```
s={0}
max_now={1}
s >= max_now
do not enter
```
else:
    max_now=s
```
max_now={0}
'''




        max_now=0
        while strs:
            s=strs.pop(0)
            output+=iteration_2_1_enter.format(s,strs)
            if s.isdigit():
                s=int(s)
                output+=IF_statement_1_if.format(s)
            else:
                output+=IF_statement_1_else.format(s,len(s))
                s=len(s)
            if s<max_now:
                output+=IF_statement_2_if.format(s,max_now)
                pass
            else:
                output+=IF_statement_2_else.format(s,max_now)
                max_now=s
        output+=iteration_2_1_do_not_enter.format(max_now)
        return {"input":input,
                "output":output,
                "answer":max_now}

#test code
solution=Solution()
a=solution.random_gennerate_list()
print(solution.maximumValue(a)["output"])