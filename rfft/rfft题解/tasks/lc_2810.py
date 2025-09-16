import random
import string


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 2810 # 题目编号
        self.name = 'Faulty Keyboard'
        self.description = "Your laptop keyboard is faulty, and whenever you type a character 'i' on it, it reverses the string that you have written. Typing other characters works as expected."
        self.url='https://leetcode.com/problems/faulty-keyboard/description/'
        self.question="You are given a string s. If the string s contains a letter i, reverse the string, otherwise, append the character to the end of the string. Return the final string." 
        self.data="The given word is {}\n"
        self.instruction="Follow the given rule to solve this problem.\nrule:"
        self.rule='''
        def finalString(self, s: str) -> str:
            t=[]
            for c in s:
                if c == "i":
                    t = t[::-1]
                else:
                    t.append(c)
            return "".join(t)       
        '''  
        self.initialize='''
1.Initialize t,s      
```
t=[]
s={}
```
2.Main loops
        '''
        self.iteration_2_1_enter='''
2.1 One iteration
```
for c in s:
```
s has not been iterated yet
c={0}
enter
'''
        self.iteration_2_1_do_not_enter='''
2.1 One iteration
```
for c in s:
```
s has been iterated
do not enter
```
t_new = "".join(t)
```
t_new={0}


So the answer is {0}
'''
        self.IF_statement_1='''
```
if c == "i":
```
c={0}
enter
```
t = t[::-1]
```
t={1}
enter
'''
        self.IF_statement_1_else='''
```
t.append(c)
```
t={0}
enter
'''
    def gen_data_from_len(self,length)->str:
        '''
        return datapoint of given length
        '''
        lowercase_letters = string.ascii_lowercase.replace('i', '')
        random_string = [random.choice(lowercase_letters) for _ in range(length - 1)]
        random_string.insert(random.randint(0, length - 1), 'i')
        return ''.join(random_string)
    def rfft_IO(self, s: str) -> str:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(s)+self.instruction+self.rule  
        output=self.question+self.initialize.format(s)
        t = []
        for c in s:
            output+=self.iteration_2_1_enter.format(c)
            if c == "i":
                t = t[::-1]
                output+=self.IF_statement_1.format(c,t)
            else:
                t.append(c)
            output+=self.IF_statement_1_else.format(c,t)
        t_new = "".join(t)
        output+=self.iteration_2_1_do_not_enter.format(t_new)
        return {"input":input,
                "output":output,
                'answer':t_new}
