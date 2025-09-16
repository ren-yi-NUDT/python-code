from typing import List
import random


class Solution:
    def random_generate(self):
        database=['../','./','x/']
        step=[]
        for i in range(10):
            step.append(random.choice(database))

        return step

    def minOperations(self, logs: List[str]) -> int:
        '''
        return rfft input_output
        '''
        question='''Q:Figure out the minimum operations to go back to the main folder (In the given list, '../' means back, '../' means stay, 'x/' means move to x)    \n'''
        data='''The given operation is {0}\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:'''
        rule='''
def minOperations(self, logs: List[str]) -> int:
    cur = 0
    while logs:
        log=logs.pop(0)
        if log == "../":
            cur = max(cur - 1, 0)
        elif log == './':
            continue
        else:
            cur += 1
    return cur
'''
        input=question+data.format(logs)+instruction+rule

        cur = 0
        lenth=len(logs)
        i=0
        initialize='''
1.Initialize logs,cur
```
logs={0}
cur=0
```
2.Main loops
'''
        iteration_1_enter='''
2.1 One iteration
```
while logs:
```
logs={0}
True
enter
```
log=logs.pop(0)
```
log={1}
'''
        iteration_1_do_not_enter='''
2.1 One iteration
```
while logs:
```
logs={0}
False
do not enter

So the answer is {1}
'''
        IF_statement_1_if='''
IF statement 1
```
if log == "../":
```
log='{0}'
enter
```
cur = max(cur - 1, 0)
```
cur=max({1},0)
cur={2}
```
i+=1
```
i={3}+1={4}
'''
        IF_statement_elif='''
IF statement 1
```
if log == "../":
```
log='{0}'
do not enter
```
elif log == './':
```
log='{0}'
enter
```
continue
```
```
i+=1
```
i={1}+1={2}
'''
        IF_statement_else='''
IF statement 1
```
if log == "../":
```
log='{0}'
do not enter
```
elif log == './':
```
log='{0}'
do not enter
```
else:
```
enter
```
cur += 1
```
cur={1}+1={2}
```
i+=1
```
i={3}+1={4}
'''
        output=initialize.format(logs)
        while logs:
            log=logs.pop(0)
            output+=iteration_1_enter.format(logs,log)
            if log == "../":
                output+=IF_statement_1_if.format(log,cur-1,max(cur-1,0),i,i+1)
                cur = max(cur - 1, 0)
            elif log == './':
                output+=IF_statement_elif.format(log,i,i+1)
                continue
            else:
                cur += 1
                output+=IF_statement_else.format(log,cur-1,cur,i,i+1)
            i+=1
        output+=iteration_1_do_not_enter.format(logs,cur)
        return {'input':input,'output':output}
    
#test code
s=Solution()
logs=s.random_generate()
print(s.minOperations(logs)['output'])