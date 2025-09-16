from typing import List


class Solution:
    def random_generate(self):
        words=[["alice","bob","charlie"],["eat","apple"],["never","gonna","give","you","up"],["apple","apple","apple","apple"],["never","gonna","let","you","dance"]]
        s=['abc','ea','nggyu','aaaa','nglyd']
        import random
        word=random.choice(words)
        s1=random.choice(s)
        return word,s1







    def isAcronym(self, words: List[str], s: str) -> bool:
        '''
        return rfft input_output
        '''
        question='''Q:Given a letter and an array of words, Try to find if s can be constructed by concatenating all the words.\n '''
        data='''words={0}\ns={1}\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:'''
        rule='''
    def isAcronym(self, words: List[str], s: str) -> bool:
        First_letter=''
        while words:
            word=words.pop(0)
            First_letter+=word[0]
        if First_letter==s:
            return True
        else:
            return False
        '''
        input=question+data.format(words,s)+instruction+rule
        output=''
        initialize='''
1.Initialize First_letter,words
```
First_letter=''
words={0}
s={1}
```
2.Main loops'''

        output+=question+initialize.format(words,s)
        iteration_2_1_enter='''
2.1 One iteration
```
while words:
```
words={0}
True
enter'''
        iteration_2_1__do_not_enter='''
2.1 One iteration
```
while words:
```
words={0}
False
do not enter
'''
        iteration_2_1_inside='''
```
word=words.pop(0)
```
word={0}
```
First_letter+=word[0]
```
First_letter={1}
'''
        IF_statement_if='''
IF_statement
```
if First_letter==s:
```
First_letter={0}
s={1}
First_letter==s
enter


So the answer is yes
'''
        IF_statement_else='''
IF_statement
```
if First_letter==s:
```
First_letter={0}
s={1}
First_letter!=s
do not enter


So the answer is no
'''

        First_letter=''
        while words:
            output+=iteration_2_1_enter.format(words)
            word=words.pop(0)
            First_letter+=word[0]
            output+=iteration_2_1_inside.format(word,First_letter)
        output+=iteration_2_1__do_not_enter.format(words)
        if First_letter==s:
            output+=IF_statement_if.format(First_letter,s)
            return {"input":input,
                    "output":output}
        else:
            output+=IF_statement_else.format(First_letter,s)
            return {"input":input,
                    "output":output}
        
#test code
solution=Solution()
words,s=solution.random_generate()
print(solution.isAcronym(words,s)["output"])