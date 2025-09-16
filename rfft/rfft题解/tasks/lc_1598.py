import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 1598 # 题目编号
        self.name = 'Crawler Log Folder'
        self.description ='Figure out the minimum operations to go back to the main folder'
        self.url='https://leetcode.com/problems/crawler-log-folder/description/'
        self.question='''Q:Figure out the minimum operations to go back to the main folder (In the given list, '../' means back, '../' means stay, 'x/' means move to x)    \n'''
        self.data='''The given operation is {0}\n'''
        self.instruction='''Follow the given rule to solve this problem.\nrule:'''
        self.rule='''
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
        self.initialize='''
1.Initialize logs,cur
```
logs={0}
cur=0
```
2.Main loops
'''
        self.iteration_1_enter='''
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
        self.iteration_1_do_not_enter='''
2.1 One iteration
```
while logs:
```
logs={0}
False
do not enter

So the answer is {1}
'''
        self.IF_statement_1_if='''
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
        self.IF_statement_elif='''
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
        self.IF_statement_else='''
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
    def gen_data_from_len(self, length: int) :
        database=['../','./','x/']
        step=[]
        for i in range(length):
            step.append(random.choice(database))
        return step
    def rfft_IO(self, logs: list) -> int:
        input=self.question+self.data.format(logs)+self.instruction+self.rule
        cur = 0
        lenth=len(logs)
        i=0
        output=self.question+self.initialize.format(logs)
        while logs:
            log=logs.pop(0)
            output+=self.iteration_1_enter.format(logs,log)
            if log == "../":
                output+=self.IF_statement_1_if.format(log,cur-1,max(cur-1,0),i,i+1)
                cur = max(cur - 1, 0)
            elif log == './':
                output+=self.IF_statement_elif.format(log,i,i+1)
                continue
            else:
                cur += 1
                output+=self.IF_statement_else.format(log,cur-1,cur,i,i+1)
            i+=1
        output+=self.iteration_1_do_not_enter.format(logs,cur)
        return {'input':input,'output':output,'answer':cur}