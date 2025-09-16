class Solution:
    def random_generate(self):
        import random
        lenth=random.randint(5,10)
        num=random.randint(1000,10**lenth)
        return num
        
    def thousandSeparator(self, n: int) -> str:
        '''
        return rfft input_output of the given data
        '''
        question="Q:Add thousand Separator to the given number\n"
        data="The given number is {0}\n"
        instruction="Follow the given rule to solve the problem.\nrule:"
        rule='''
def thousandSeparator(self, n: int) -> str:
    s = list(str(n))
    r = len(s) - 1
    count = 1
    while r > 0:
        if count == 3:
            s.insert(r,'.')
            r -= 1
            count = 1
        count += 1
        r -= 1
    return ''.join(s)
'''
        initialize='''
1.Initialize n,s,r,count
```
n={0}
s={1}
r={2}
count={3}
```
2.Main loops
'''
        input=question+data.format(n)+instruction+rule
        s = list(str(n))
        r = len(s) - 1
        count = 1
        output=initialize.format(n,s,r,count)
        iteration_2_1_enter='''
2.1 One iteration
```
while r > 0:
```
r={0}
r>0
enter
'''
        IF_statement_1_enter='''
IF statement
```
if count == 3:
```
count={0}
count==3
enter
```
s.insert(r,'.')
```
s={1}
```
r -= 1
```
r={2}-1={3}
```
count=1
```
'''
        IF_statement_1_do_not_enter='''
IF statement
```
if count == 3:
```
count={0}
count!=3
do not enter
'''
        iteration_2_1_enter_inside='''
```
count += 1
```
count={0}+1={1}
```
r -= 1
```
r={2}-1={3}
'''
        iteration_2_1_do_not_enter='''
2.1 One iteration
```
while r > 0:
```
r={0}
r==0
do not enter
```
return ''.join(s)
```

So the answer is {1}

'''

        while r > 0:
            output+=iteration_2_1_enter.format(r)
            if count == 3:
                s.insert(r,'.') 
                r -= 1
                count = 1
                output+=IF_statement_1_enter.format(count,s,r+1,r)
            else:
                output+=IF_statement_1_do_not_enter.format(count)
            count += 1  
            r -= 1
            output+=iteration_2_1_enter_inside.format(count,count+1,r+1,r)
        output+=iteration_2_1_do_not_enter.format(r,''.join(s))
        return {'input':input,'output':output}
    
#test code
solution=Solution()
n=solution.random_generate()
print(solution.thousandSeparator(n)['output'])

