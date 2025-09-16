import random
import string
random.seed(42)
class Solution:
    def ramdom_generation(self):  #generate two words randomly
        length = random.randint(1, 10)
        letters = string.ascii_lowercase
        arrangement1 = ''.join(random.sample(letters, length))
        arrangement2 = ''.join(random.sample(letters, length))
        return arrangement1, arrangement2
    def valid_anagram(self, s: str, t: str) -> bool:
        '''
        return rfft input-output of given data
        '''
        data="the given data is "+s+"  "+t+"\n"
        question = "question:Determine whether the one word can be converted into another word through alphabetical order adjustment \n"
        instruction = "Follow the given rule to solve the question.\nrule: "
        rule = '''
def valid_anagram(self, s: str, t: str) -> bool:
        alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        list_s=[]
        list_t=[]
        while alphabet:
            letter=alphabet.pop(0)
            s1=s.count(letter)
            t1=t.count(letter)
            list_s.append(s1)
            list_t.append(t1)
        if list_t==list_s:
            return True
        else:
            return False\n'''
        input=question+instruction+rule+data
        output=""
        initialize='''
1.Initialize alphabet,list_s,list_t,s,t
```
alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
list_s=[]
list_t=[]
s='{}'
t='{}'
```
2.Main loops'''
        iteration_2_1='''
2.1 one iteration
```
while alphabet:
```
alphabet={0}
enter
```
letter=alphabet.pop(0)
```
letter='{1}'
```
s1=s.count(letter)
```
s1={2}
```
t1=t.count(letter)
```
t1={3}
```
list_s.append(s1)
```
list_s={4}
```
list_t.append(t1)
```
list_t={5}
'''
        return_result_yes='''
```
if list_t==list_s:
```
enter
```
position='yes'
```

So the answer is {}.'''
        return_result_no='''
```
if list_t!=list_s:
```
enter
```
position='no'
```

So the answer is {}.'''
        alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        list_s=[]
        list_t=[]
        output+=initialize.format(s,t)
        while alphabet:
            letter=alphabet.pop(0)
            s1=s.count(letter)
            t1=t.count(letter)
            list_s.append(s1)
            list_t.append(t1)
            output+=iteration_2_1.format(alphabet,letter,s1,t1,list_s,list_t)
        if list_t==list_s:
            #if two words could be coonverted
            #enter
            position='yes'
            output+=return_result_yes.format(position)
        elif list_t!=list_s:
            #if two words couldn't be coonverted
            position='no'
            output+=return_result_no.format(position)

        ans=position
        
        return {"input":input,
                "output":output,
                "answer":ans}
#test code
k=1
solution = Solution()
while k<10:
    s, t = solution.ramdom_generation()
    print(solution.valid_anagram(s, t)["output"])  
    k+=1

    


      
    

    
        
