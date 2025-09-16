import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 2828 # 题目编号
        self.name = 'Check if a String Is an Acronym of Words'
        self.description = 'Dtermine whether a string is an acronym of given words'
        self.url='https://leetcode.com/problems/check-if-a-string-is-an-acronym-of-words/description/'
        self.question='''Q:Given a letter and an array of words, Try to find if s can be constructed by concatenating all the words.\n '''
        self.data='''words={0}\ns={1}\n'''
        self.instruction='''Follow the given rule to solve this problem.\nrule:'''
        self.rule='''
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
        self.initialize='''
1.Initialize First_letter,words
```
First_letter=''
words={0}
s={1}
```
2.Main loops'''
        self.iteration_2_1_enter='''
2.1 One iteration
```
while words:
```
words={0}
True
enter'''
        self.iteration_2_1__do_not_enter='''
2.1 One iteration
```
while words:
```
words={0}
False
do not enter
'''
        self.iteration_2_1_inside='''
```
word=words.pop(0)
```
word={0}
```
First_letter+=word[0]
```
First_letter={1}
'''
        self.IF_statement_if='''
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
        self.IF_statement_else='''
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
    def gen_data_from_len(self,lenth):
        '''
        return datapoint of given length
        '''
        with open('names.txt','r')as infile:
            lines=infile.readlines()
        words=[]
        for i in range(lenth):
            words.append(lines[random.randint(2,200)].strip())
        s=''
        for j in range(lenth):
            s+=words[j][0]
        sign=random.randint(0,1)
        if sign==0:
            words.pop()
            words.append('S')
        else:
            pass
        return {"words":words,'s':s}
    def rfft_IO(self, words: list, s: str) -> bool:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(words,s)+self.instruction+self.rule
        output=self.question+self.initialize.format(words,s)
        First_letter=''
        while words:
            output+=self.iteration_2_1_enter.format(words)
            word=words.pop(0)
            First_letter+=word[0]
            output+=self.iteration_2_1_inside.format(word,First_letter)
        output+=self.iteration_2_1__do_not_enter.format(words)
        if First_letter==s:
            output+=self.IF_statement_if.format(First_letter,s)
            return {"input":input,
                    "output":output,
                    "answer":True}
        else:
            output+=self.IF_statement_else.format(First_letter,s)
            return {"input":input,
                    "output":output,
                    "answer":False}


