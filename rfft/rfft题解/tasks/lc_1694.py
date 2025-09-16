import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 1694# 题目编号
        self.name = 'Reformat Phone Number'
        self.description = 'Reformat the given phone number into right format'
        self.url='https://leetcode.com/problems/reformat-phone-number/description/'
        self.question='''Q:Reformat the phone number\n'''
        self.data='''The given phone number is {}\n'''
        self.instruction='''Follow the given rule to solve this problem.\nrule:'''
        self.rule='''
def reformatNumber(self, number_str: str) -> str:
    number_valid = number_str.replace('-','').replace(' ','')
    index = 0
    tmp =[]
    d1=0
    d2=0
    d3=0
    d4=0
    number=[i for i in number_valid]
    lenth=len(number)
    while index < lenth:
        if index+4 < lenth:
            d1=number.pop(0)
            d2=number.pop(0)
            d3=number.pop(0)
            tmp.append(d1)
            tmp.append(d2)
            tmp.append(d3)
            tmp.append('-')
            index+=3
        elif index+4==lenth:
            d1=number.pop(0)
            d2=number.pop(0)
            d3=number.pop(0)
            d4=number.pop(0)
            tmp.append(d1)
            tmp.append(d2)
            tmp.append('-')
            tmp.append(d3)
            tmp.append(d4)
            index+=4
        elif index+3==lenth:
            d1=number.pop(0)
            d2=number.pop(0)
            d3=number.pop(0)
            tmp.append(d1)
            tmp.append(d2)
            tmp.append(d3)
            index+=3
        elif index+2==lenth:
            d1=number.pop(0)
            d2=number.pop(0)
            tmp.append(d1)
            tmp.append(d2)
            index+=2
    return ''.join(tmp)
'''
        self.initialize='''
1.Initialize number_str,number_valid,index,tmp,d1,d2,d3,d4,number,lenth
```
number_str={0}
number_valid=number_str.replace('-','').replace(' ','')
index=0
tmp=[]
d1=0
d2=0
d3=0
d4=0
number=[i for i in number_valid]
lenth=len(number)
```
number_valid={1}
number={2}
lenth={3}
2.Main loop
'''
        self.iteration_1_enter='''
2.1 One iteration
```
while index < lenth:
```
index={0}
lenth={1}
index<lenth
enter
'''
        self.IF_statement_1_if_enter='''
IF statement 1
```
if index+4 < lenth:
```
index+4={0}+4={1}
lenth={2}
{1}<{2}
enter
'''
        self.IF_statement_1_if_body='''
```
d1=number.pop(0)
d2=number.pop(0)
d3=number.pop(0)
```
d1={0},d2={1},d3={2}
```
tmp.append(d1)
tmp.append(d2)
tmp.append(d3)
tmp.append('-')
```
tmp={3}
```
index+=3
```
index={4}+3={5}
'''
        self.IF_statement_elif_1_enter='''
IF statement 1
```
if index+4<lenth:
```
index+4={0}+4={1}
lenth={2}
{1}={2}
do not enter
```
elif index+4==lenth:
```
{1}={2}
enter
'''
        self.IF_statement_elif_1_body='''
```
d1=number.pop(0)
d2=number.pop(0)
d3=number.pop(0)
d4=number.pop(0)
```
d1={0},d2={1},d3={2},d4={3}
```
tmp.append(d1)
tmp.append(d2)
tmp.append('-')
tmp.append(d3)
tmp.append(d4)
```
tmp={4}
```
index+=4
```
index={5}+4={6}
'''
        self.IF_statement_elif_2_enter='''
IF statement 1
```
if index+4<lenth:
```
index+4={0}+4={1}
lenth={2}
{1}>{2}
do not enter
```
elif index+4==lenth:
```
{1}>{2}
do not enter
```
elif index+3==lenth:
```
index+3={0}+3={2}
{2}={2}
enter
'''
        self.IF_statement_elif_2_body='''
```
d1=number.pop(0)
d2=number.pop(0)
d3=number.pop(0)
```
d1={0},d2={1},d3={2}
```
tmp.append(d1)
tmp.append(d2)
tmp.append(d3)
```
tmp={3}
```
index+=3
```
index={4}+3={5}        
'''
        self.IF_statement_elif_3_enter='''
 IF statement 1
```
if index+4<lenth:
```
index+4={0}+4={1}
lenth={2}
{1}>{2}
do not enter
```
elif index+4==lenth:
```
index+4={0}+4={1}
lenth={2}
{1}>{2}
do not enter
```
elif index+3==lenth:
```
index+3={0}+3={3}
lenth={2}
{3}!={2}
do not enter
```
elif index+2==lenth:
```
index+2={0}+2={4}
lenth={2}
{4}={2}
enter
'''
        self.IF_statement_elif_3_body='''
```
d1=number.pop(0)
d2=number.pop(0)
```
d1={0},d2={1}
```
tmp.append(d1) 
tmp.append(d2)
```
tmp={2}
```
index+=2
```
index={3}+2={4}       
'''
        self.iteration_1_do_not_enter='''
2.1 One iteration
```
while index < lenth:
```
index={0}
lenth={1}
{1}={0}
do not enter
```
phone=''.join(tmp)
```
So the reformatted phone number is {2}
'''
    def gen_data_from_len(self,length)->str:
        '''
        return datapoint of given length
        '''
        phone_number_dataset=['1','2','3','4','5','6','7','8','9','-',' ']
        phone_number=[]
        for i in range(length):
            phone_number.append(random.choice(phone_number_dataset))
        return ''.join(phone_number)
    def rfft_IO(self, number_str: str) -> str:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(number_str)+self.instruction+self.rule
        number_valid = number_str.replace('-','').replace(' ','')
        index = 0
        tmp =[]       
        d1=0
        d2=0
        d3=0
        d4=0
        number=[i for i in number_valid]
        lenth=len(number)
        output=self.question+self.initialize.format(number_str,number_valid,number,lenth)
        while index < lenth:
            output+=self.iteration_1_enter.format(index,lenth)
            if index+4 < lenth:
                output+=self.IF_statement_1_if_enter.format(index,index+4,lenth)
                d1=number.pop(0)
                d2=number.pop(0)
                d3=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                tmp.append(d3)
                tmp.append('-')
                index+=3
                output+=self.IF_statement_1_if_body.format(d1,d2,d3,tmp,index-3,index)
            elif index+4==lenth:
                output+=self.IF_statement_elif_1_enter.format(index,index+4,lenth)
                d1=number.pop(0)
                d2=number.pop(0)
                d3=number.pop(0)
                d4=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                tmp.append('-')
                tmp.append(d3)
                tmp.append(d4)
                index+=4
                output+=self.IF_statement_elif_1_body.format(d1,d2,d3,d4,tmp,index-4,index)
            elif index+3==lenth:
                output+=self.IF_statement_elif_2_enter.format(index,index+4,lenth)
                d1=number.pop(0)
                d2=number.pop(0)
                d3=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                tmp.append(d3)
                index+=3
                output+=self.IF_statement_elif_2_body.format(d1,d2,d3,tmp,index-3,index)

            elif index+2==lenth:
                output+=self.IF_statement_elif_3_enter.format(index,index+4,lenth,index+3,index+2)
                d1=number.pop(0)
                d2=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                index+=2
                output+=self.IF_statement_elif_3_body.format(d1,d2,tmp,index-2,index)
        phone=''.join(tmp)
        output+=self.iteration_1_do_not_enter.format(index,lenth,phone)
        return {"input":input,
        "output":output,
        "answer":phone}