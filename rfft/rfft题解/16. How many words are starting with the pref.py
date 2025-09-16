from typing import List


class Solution:
    def random_generator(self):
        import random
        words_all=(['apple','banana','application','grape','watermelon'],["orange", "grape", "kiwi"],["hello", "world", "hi", "hey"], ["cat", "car", "cab", "dog", "door"])
        pref_all=["app", "gra", "he", "ca"]
        idx=random.randint(0,3)
        words=words_all[idx]
        pref=pref_all[idx]
        return words,pref




    def prefixCount(self, words: List[str], pref: str) -> int:
        '''
        return rfft input-output
        '''
        question="Q:Find how many words is start with pref\n"
        data="words={0},pref={1}\n"
        instruction="Follow the given rules to solve the problem\nrule:"
        rule='''
def prefixCount(self, words: List[str], pref: str) -> int:
    time=0
    iteration_time=0
    lenth=len(words)
    while iteration_time<lenth:
        word=words.pop(0)
        if word.startswith(pref):
            time+=1
        iteration_time+=1
    return time
'''
        input=question+data.format(words,pref)+instruction+rule
        output=''


        time=0
        iteration_time=0
        lenth=len(words)
        initialize='''
1.Initialize time,iteration_time,lenth
```
time=0
iteration_time=0
lenth={0}
```
2.Main loops'''
        output+=initialize.format(lenth)
        iteration_2_1_enter='''
2.1 One iteration
```
while iteration_time<lenth:
```
iteration_time={0}
lenth={1}
iteration_time<lenth
enter
```
word=words.pop(0)
```
word={2}
'''
        iteration_2_1__do_not_enter='''
2.1 One iteration
```
while iteration_time<lenth:
```
iteration_time={0}
lenth={1}
iteration_time=lenth
do not enter

So the answer is {2}

'''
        iteration_time_plus='''
```
iteration_time+=1
```
iteration_time={1}+1={0}
'''
        IF_statement_enter='''
If_statement
```
if word.startswith(pref):
```
word={0}
pref={1}
True
enter
```
time+=1
```
time={3}+1={2}
'''
        IF_statement_do_not_enter='''
If_statement
```
if word.startswith(pref):
```
word={0}
pref={1}
False
do not enter
'''
        while iteration_time<lenth:
            word=words.pop(0)
            output+=iteration_2_1_enter.format(iteration_time,lenth,word)
            if word.startswith(pref):
                time+=1
                output+=IF_statement_enter.format(word,pref,time,time-1)
            output+=IF_statement_do_not_enter.format(word,pref)
            iteration_time+=1
            output+=iteration_time_plus.format(iteration_time,iteration_time-1,time)
        output+=iteration_2_1__do_not_enter.format(iteration_time,lenth,time)
        return {'input':input,
                'output':output}

#test code
s=Solution()
words,pref=s.random_generator()
print(s.prefixCount(words,pref)["output"])

