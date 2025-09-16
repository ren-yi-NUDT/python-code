import random


class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 2544 
        self.name = "Alternate Digit Sum" 
        self.description = '''For a given number,change the alternate digit'sign and add up them'''
        self.url='https://leetcode.com/problems/alternating-digit-sum/description/'
        self.question='''Q:An positive intenger n,the most significant digit is assigned a positive sign.Each other digit has an opposite sign to its adjacent digits.Return their sum\n'''
        self.data="The given intenger is {}\n"
        self.instruction= "Follow the given rule to solve the question.\nrule: "
        self.rule='''
    def alternateDigitSum(self, n: int) -> int:
        sign=1
        while n>10:
            last_digit=n%10
            n=n//10
            ans+=sign*last_digit
            sign=-sign
        if sign>0:
            ans+=n%10
        else:
            ans=ans*-1
            ans+=n%10
        return ans
'''
        self.initialize='''
1.Initialize sign,n
```
ans=0
sign=1
n={}
```
2.Main loops'''
        self.iteration_2_1_enter='''
2.1 One iteration
```
while n>10:
```
n={0}
enter
'''
        self.iteration_2_1__do_not_enter='''
2.1 One iteration
```
while n>10:
```
n={0}
do not enter
'''     
        self.iteration_2_1_enter_inside='''
```
last_digit=n%10
```
last_digit={1}%10={0}
```
n=n//10
```
n={1}//10={2}
```
ans+=sign*last_digit
```
ans= {3}*{0}+{4}={5}
```
sign=-sign
```
sign={6}
'''     
        self.IF_statement_enter='''
IF_statement
```
if sign>0:
```
sign={0}>0
enter
```
ans+=n%10
```
n%10={2}
ans={1}+{2}={3}

So the answer is {1}
'''
        self.IF_statement_do_not_enter_1='''
IF_statement
```
if sign>0:
```
sign={0}<0
do not enter
```
else:
    ans=ans*-1
```
ans={1}'''
        self.IF_statement_do_not_enter_2='''
```
ans+=n%10
```
n%10={2}%10={0}
ans={3}+{0}={1}


So the answer is {1}
'''
    def gen_data_from_len(self,length:int) -> int:
        '''
        return datapoint of given length
        '''
        data=0
        for i in range(length):
            n=random.randint(1,9)
            data+=n*10**i
        return data
    def rfft_IO(self, n: int) -> int:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        '''
        input=self.question+self.data.format(n)+self.instruction+self.rule
        ans=0
        sign=1
        output=self.question+self.initialize.format(n)
        while n>10:
            output+=self.iteration_2_1_enter.format(n)
            n1=n
            last_digit=n%10
            n=n//10
            ans+=sign*last_digit
            sign=-sign
            output+=self.iteration_2_1_enter_inside.format(last_digit,n1,n,-sign,ans+sign*last_digit,ans,sign)
        output+=self.iteration_2_1__do_not_enter.format(n)
        if sign>0:
            ans+=n%10
            output+=self.IF_statement_enter.format(sign,ans-n%10,n%10,ans)
        else:
            ans=ans*-1
            output+=self.IF_statement_do_not_enter_1.format(sign,ans)
            ans+=n%10
            output+=self.IF_statement_do_not_enter_2.format(n%10,ans,n,ans-n%10)  
            
        return {"input":input,
                "output":output,
                'answer':ans}

