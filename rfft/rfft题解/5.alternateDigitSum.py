import random 
class Solution:
    def random_generate(self):
        n=random.randint(1,10000)
        return n
    

    def alternateDigitSum(self, n: int) -> int:
        #You are given a positive integer n. The most significant digit is assigned a positive sign.
        #Each other digit has an opposite sign to its adjacent digits.
        #Return the sum of all digits with their corresponding sign.
        '''
        return rfft input-output of given data
        '''
        question='''Q:An positive intenger n,the most significant digit is assigned a positive sign.Each other digit has an opposite sign to its adjacent digits.Return their sum\n'''
        data="The given intenger is {}\n"
        instruction= "Follow the given rule to solve the question.\nrule: "
        rule='''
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
        input=question+data.format(n)+instruction+rule
        ans=0
        sign=1
        initialize='''
1.Initialize sign,n
```
ans=0
sign=1
n={}
```
2.Main loops'''
        output=initialize.format(n)
        iteration_2_1_enter='''
2.1 One iteration
```
while n>10:
```
n={0}
enter
'''
        iteration_2_1__do_not_enter='''
2.1 One iteration
```
while n>10:
```
n={0}
do not enter
'''     
        iteration_2_1_enter_inside='''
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
        IF_statement_enter='''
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
        IF_statement_do_not_enter_1='''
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
        IF_statement_do_not_enter_2='''
```
ans+=n%10
```
n%10={2}%10={0}
ans={3}+{0}={1}


So the answer is {1}
'''

        while n>10:
            output+=iteration_2_1_enter.format(n)
            n1=n
            last_digit=n%10
            n=n//10
            ans+=sign*last_digit
            sign=-sign
            output+=iteration_2_1_enter_inside.format(last_digit,n1,n,-sign,ans+sign*last_digit,ans,sign)
        output+=iteration_2_1__do_not_enter.format(n)
        if sign>0:
            ans+=n%10
            output+=IF_statement_enter.format(sign,ans-n%10,n%10,ans)
        else:
            ans=ans*-1
            output+=IF_statement_do_not_enter_1.format(sign,ans)
            ans+=n%10
            output+=IF_statement_do_not_enter_2.format(n%10,ans,n,ans-n%10)  
            
        return {"input":input,
                "output":output,
                'answer':ans}
#test code
solution=Solution()
n=solution.random_generate()
print(solution.alternateDigitSum(n)["input"])
print(solution.alternateDigitSum(n)["output"])