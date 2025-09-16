class Solution:
    def random_generate(self):
        '''
        generate a random phone number
        '''
        import random
        phone_number_dataset=['1','2','3','4','5','6','7','8','9','-',' ']
        phone_number=[]
        for i in range(5,12):
            phone_number.append(random.choice(phone_number_dataset))
        return ''.join(phone_number)



    def reformatNumber(self, number_str: str) -> str:
        '''
        return rfft input_output
        '''
        question='''Q:Reformat the phone number\n'''
        data='''The given phone number is {}\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:'''
        rule='''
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
        input=question+data.format(number_str)+instruction+rule
        number_valid = number_str.replace('-','').replace(' ','')
        index = 0
        tmp =[]       
        d1=0
        d2=0
        d3=0
        d4=0
        number=[i for i in number_valid]
        lenth=len(number)
        initialize='''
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
        output=initialize.format(number_str,number_valid,number,lenth)
        iteration_1_enter='''
2.1 One iteration
```
while index < lenth:
```
index={0}
lenth={1}
index<lenth
enter
'''
        IF_statement_1_if_enter='''
IF statement 1
```
if index+4 < lenth:
```
index+4={0}+4={1}
lenth={2}
{1}<{2}
enter
'''
        IF_statement_1_if_body='''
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
        IF_statement_elif_1_enter='''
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
        IF_statement_elif_1_body='''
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
        IF_statement_elif_2_enter='''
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
        IF_statement_elif_2_body='''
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
        IF_statement_elif_3_enter='''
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
        IF_statement_elif_3_body='''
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
        iteration_1_do_not_enter='''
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
        while index < lenth:
            output+=iteration_1_enter.format(index,lenth)
            if index+4 < lenth:
                output+=IF_statement_1_if_enter.format(index,index+4,lenth)
                d1=number.pop(0)
                d2=number.pop(0)
                d3=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                tmp.append(d3)
                tmp.append('-')
                index+=3
                output+=IF_statement_1_if_body.format(d1,d2,d3,tmp,index-3,index)
            elif index+4==lenth:
                output+=IF_statement_elif_1_enter.format(index,index+4,lenth)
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
                output+=IF_statement_elif_1_body.format(d1,d2,d3,d4,tmp,index-4,index)
            elif index+3==lenth:
                output+=IF_statement_elif_2_enter.format(index,index+4,lenth)
                d1=number.pop(0)
                d2=number.pop(0)
                d3=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                tmp.append(d3)
                index+=3
                output+=IF_statement_elif_2_body.format(d1,d2,d3,tmp,index-3,index)

            elif index+2==lenth:
                output+=IF_statement_elif_3_enter.format(index,index+4,lenth,index+3,index+2)
                d1=number.pop(0)
                d2=number.pop(0)
                tmp.append(d1)
                tmp.append(d2)
                index+=2
                output+=IF_statement_elif_3_body.format(d1,d2,tmp,index-2,index)
        phone=''.join(tmp)
        output+=iteration_1_do_not_enter.format(index,lenth,phone)
        return {"input":input,
        "output":output}

#test code
solution=Solution()
phone_number=solution.random_generate()
print(solution.reformatNumber(phone_number)['output'])