import random
import string
from typing import Counter


class Solution:
    def generate_random_word(self, length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))
    

    def equalFrequency(self, word: str) -> bool:
        #You are given a 0-indexed string word, consisting of lowercase English letters. 
        #You need to select one index and remove the letter at that index from word so that the frequency of every letter present in word is equal.
        #Return true if it is possible to remove one letter so that the frequency of all letters in word are equal, and false otherwise.
        '''
        return rfft input-output of given data
        '''
        question='''Q:Try to remove one letter from word so that the frequency of every letter present in word is equal.\n'''
        data='''The given word is {}\n'''
        instruction='''Follow the given rule to solve the question.\nrule:'''
        rule='''
    def equalFrequency(self, word: str) -> bool:
        lenth=len(word)
        iteration_time=0
        while iteration_time<lenth:
            new_word=word[:iteration_time]+word[iteration_time+1:]
            cnt=Counter(new_word)
            cnt_list=cnt.values()
            word_set=set(cnt_list)
            iteration_time+=1
            if len(word_set)==1:
                return True
            else:
                pass
        return False
        '''
        input=question+data.format(word)+instruction+rule
        initialize='''
1.Initialize lenth,iteration_time,word
```
lenth=len(word)
iteration_time=0
word={0}
```
lenth={1}

2.Main loops
```
'''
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
new_word=word[:iteration_time]+word[iteration_time+1:]
```
new_word={2}
```
cnt=Counter(new_word)
```
cnt={3}
```
cnt_list=cnt.values()
```
cnt_list={4}
```
word_set=set(cnt_list)
```
word_set={5}
```
iteration_time+=1
```
iteration_time={0}+1={6}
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

So the answer is False
'''
        IF_statement_enter='''
IF_statement
```
if len(word_set)==1:
```
len(word_set)={0}
enter
```
return True
```
So the answer is True
'''
        IF_statement_do_not_enter='''
IF_statement
```
if len(word_set)==1:
```
len(word_set)={0}
do not enter
```
else:
    pass
'''

       
        lenth=len(word)
        iteration_time=0
        output=question+initialize.format(word,lenth)
        while iteration_time<lenth:
            new_word=word[:iteration_time]+word[iteration_time+1:]
            cnt=Counter(new_word)
            cnt_list=cnt.values()
            word_set=set(cnt_list)
            iteration_time+=1
            output+=iteration_2_1_enter.format(iteration_time-1,lenth,new_word,cnt,cnt_list,word_set,iteration_time)
            if len(word_set)==1:
                output+=IF_statement_enter.format(len(word_set))
                return {"input":input,
                        "output":output}
            else:
                output+=IF_statement_do_not_enter.format(len(word_set))
                pass
        output+=iteration_2_1__do_not_enter.format(iteration_time,lenth)
        return {"input":input,
                "output":output}



#test code
solution=Solution()
word=solution.generate_random_word()
print(solution.equalFrequency(word)["output"])
    
        