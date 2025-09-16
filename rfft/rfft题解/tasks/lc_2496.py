import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 2496 # 题目编号
        self.name = "Maximum value of a string in an array" # 题目名称
        self.description = "Given an array strs of alphanumeric strings, return the maximum value of any string in strs by referring some specific rule."
        self.url='https://leetcode.com/problems/maximum-value-of-a-string-in-an-array/description/'
        self.question="Q:For strings, its value equals to its lenth. For numbers, its value equals to itself. Now, an list containing strings ans numbers is given.Please work out its biggest value\n"
        self.data="The given list is {}\n"
        self.instruction= "Follow the given rule to solve the question.\nrule: "
        self.rule='''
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
        self.initialize='''
1.Initialize strs,max_now
```
strs={}
max_now=0
```
2.Main loops
'''
        self.iteration_2_1_enter='''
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
        self.iteration_2_1_do_not_enter='''
2.1 One iteration
```
while strs:
```
strs=False
do not enter

So the answer is {0}
'''
        self.IF_statement_1_if='''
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
        self.IF_statement_1_else='''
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
        self.IF_statement_2_if='''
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
        self.IF_statement_2_else='''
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
    def gen_data_from_len(self,length:int) ->list:
        '''
        return datapoint of given length
        '''
        list_length = length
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
    def rfft_IO(self, strs: list) -> int:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(strs)+self.instruction+self.rule
        output=self.question+self.initialize.format(strs)
        max_now=0
        while strs:
            s=strs.pop(0)
            output+=self.iteration_2_1_enter.format(s,strs)
            if s.isdigit():
                s=int(s)
                output+=self.IF_statement_1_if.format(s)
            else:
                output+=self.IF_statement_1_else.format(s,len(s))
                s=len(s)
            if s<max_now:
                output+=self.IF_statement_2_if.format(s,max_now)
                pass
            else:
                output+=self.IF_statement_2_else.format(s,max_now)
                max_now=s
        output+=self.iteration_2_1_do_not_enter.format(max_now)
        return {"input":input,
                "output":output,
                "answer":max_now}

