import random

class Solution:
    def random_generate(self):
        sentence=["leetcode exercises sound delightful","eetcode","leetcode eats soul","Leetcode is cool","happy Leetcode","Leetcode","I like Leetcode","how are you","good morning"]
        sen="".join(random.sample(sentence,1))
        return sen
    


    def isCircularSentence(self, sentence: str) -> bool:
        #Determine whether the given sentence is a loop sentence.
        '''
        return rfft input-output of given data
        '''
        question='Try to analyze whether a given sentence is a loop sentence\n'
        data="The given sentence is {0}\n"
        instruction= "Follow the given rule to solve the question.\nrule: "
        rule='''
    def isCircularSentence(self, sentence: str) -> bool:
        sen=sentence.split()
        lenth=len(sen)
        first_word=sen.pop(0)
        last_word=sen.pop(lenth-2)
        if first_word[0]==last_word[-1]:
            return True
        else:
            return False
'''
        input=question+data.format(sentence)+instruction+rule
        initialize='''
1.Initialize sentence
```
sentence={0}
```
2.Main loops
'''
        output=initialize.format(sentence)
        main_loop_1='''
```
sen=sentence.split()
```
sen={0}
```
lenth=len(sen)
```
lenth={1}
'''
        main_loop_2='''
```
first_word=sen.pop(0)
```
first_word={0}
```
last_word=sen.pop(lenth-2)
```
last_word={1}
'''
        
        
        IF_statement_enter='''
IF_statement
```
if first_word[0]==last_word[-1]:
```
first_word[0]={0}
last_word[-1]={1}
first_word[0]==last_word[-1]
enter

So the answer is yes
'''
        IF_statement_else='''
IF_statement
```
if first_word[0]==last_word[-1]:
```
first_word[0]={0}
last_word[-1]={1}
first_word[0]!=last_word[-1]
do not enter
```
else:
```

So the answer is no
'''
        sen=sentence.split()
        lenth=len(sen)
        output+=main_loop_1.format(sen,lenth)
        first_word=sen.pop(0)
        last_word=sen.pop(lenth-2)
        output+=main_loop_2.format(first_word,last_word)
        if first_word[0]==last_word[-1]:
            output+=IF_statement_enter.format(first_word[0],last_word[-1])
            return {"input":input,
                    "output":output}
        else:
            output+=IF_statement_else.format(first_word[0],last_word[-1])
            return {"input":input,
                    "output":output}
#test code
solution=Solution()
print(solution.isCircularSentence(solution.random_generate())["output"])