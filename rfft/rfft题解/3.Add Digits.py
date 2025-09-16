import random
class Solution:
    def random_generater(self):
        ran=random.randint(1,10000)
        return ran

    
    def add_digits(self, num: int) -> int:
        #Give an integer num, repeatedly add all its digits until the result has only one digit, and return it.
        '''
        return rfft input-output of given data
        '''
        data="The given intenger 'num' is {}\n"
        question="Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.\n"
        instruction= "Follow the given rule to solve the question.\nrule: "
        rule='''
def add_digits(self, num: int) -> int:
        while num>10:
            a=num//10
            b=num%10
            num=a+b
        return num\n'''
        input=question+data.format(num)+instruction+rule
        output='Q:Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.'
        initialize='''
1.Initialize a,b,num
```
a=0
b=0
num={}
```
2.Main loops'''
        iteration_2_1_enter='''
2.1 one iteration
```
while num>10:
```
num={0}
enter
```
a=num//10
```
a={1}
```
b=num%10
```
b={2}
```
num=a+b
```
num= {1} + {2} = {3}'''
        iteration_2_1_not_enter='''
```
while num>10:
```
num={0}<=10
do not enter

So the result is {0}'''
        initialize.format(num)
        while num>10:
            #add digits until the last digit
            a=num//10
            b=num%10
            output+=iteration_2_1_enter.format(num,a,b,a+b)
            num=a+b
        output+=iteration_2_1_not_enter.format(num)
        answer=num
        return {"input":input,
                "output":output,
                "answer":answer}
#test code
solution=Solution()
k=1
while k<10:
    random_=solution.random_generater()
    print(solution.add_digits(random_)["input"])
    print(solution.add_digits(random_)["output"])
    k+=1 