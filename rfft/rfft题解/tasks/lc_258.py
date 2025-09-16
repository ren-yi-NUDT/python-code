import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 258
        self.name='Add Digits'
        self.description='Given an integer num, repeatedly add up all its digits until the result has only one digit.'
        self.url='https://leetcode.com/problems/add-digits/description/'
        self.data="The given intenger 'num' is {}\n"
        self.question="Q:Given an integer num, repeatedly add up all its digits until the result has only one digit, and return it.\n"
        self.instruction= "Follow the given rule to solve the question.\nrule: "
        self.rule='''
def add_digits(self, num: int) -> int:
        while num>10:
            a=num//10
            b=num%10
            num=a+b
        return num\n'''
        self.initialize='''
1.Initialize a,b,num
```
a=0
b=0
num={}
```
2.Main loops'''
        self.iteration_2_1_enter='''
2.1 one iteration
```
while num>10:
```
num={0}
enter
```
a=num//10
```
a={0}//10={1}
```
b=num%10
```
b={0}%10={2}
```
num=a+b
```
num= {1} + {2} = {3}'''
        self.iteration_2_1_not_enter='''
```
while num>10:
```
num={0}<=10
do not enter

So the result is {0}'''
    def gen_data_from_len(self, length: int) -> int:
        '''
        return datapoint of given length
        '''
        nums=0
        for i in range(0,length):
            num=random.randint(1,9)
            nums+=num*10**(i+1)
        return nums
        
    def rfft_IO(self, num: int) -> int:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(num)+self.instruction+self.rule
        output=self.question
        while num>10:
            #add digits until the last digit
            a=num//10
            b=num%10
            output+=self.iteration_2_1_enter.format(num,a,b,a+b)
            num=a+b
        output+=self.iteration_2_1_not_enter.format(num)
        answer=num
        return {"input":input,
                "output":output,
                "answer":answer}
