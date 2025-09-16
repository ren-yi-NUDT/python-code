import random
class Dataset_Generator:
    def gen_data_form_len(self,length):
        pattern=[]
        for i in range(length//2):
            pattern.append(chr(random.randint(97,100)))
        words=[]
        for i in range(length):
            word=[]
            k=random.randint(0,5)
            for j in range(length//2):               
                word.append(chr(random.randint(97+k,100+k)))
            words.append(word)
        return words,pattern


    def rfft_IO(self, words, pattern: str) :
        question='''Try to find whether a word in a list matches a given pattern.\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:\n'''
        data="The given list is {0} and the pattern is {1}.\n"""
        rule='''
def findAndReplacePattern(self, words, pattern: str) -> List[str]:
    r=[]
    d0={}
    p0=[]
    c=0
    while pattern:
        i=pattern.pop(0)
        if i not in d0:
            c+=1
            d0[i]=c
            p0.append(c)
        else:
            p0.append(d0[i])
    while words:
        w=words.pop(0)
        d={}
        p=[]
        c=0
        w_list=[x for x in w]
        while w_list:
            z=w_list.pop(0)
            if z not in d:
                c+=1
                d[z]=c
                p.append(c)
            else:
                p.append(d[z])
        if p==p0:
            r.append(w)
    return r
'''
        initialize='''
1.Initialize words,pattern,r,d0,p0,c
```
words={0}
pattern={1}
r=[]
d0={2}
p0=[]
c=0
```
2.Main loops'''
        iteration_2_1_enter='''
2.1 One iteration
```
while pattern:
```
pattern={0}
True
enter'''
        iteration_2_1_inside='''
```
i=pattern.pop(0)
```
i={0}'''
        IF_statement_1_if='''
2.1.1 IF statement
```
if i not in d0:
```
i={0}
d0={1}
i not in d0
enter'''
        IF_statement_1_inside='''
```
c+=1
```
c={0}+1={1}
```
d0[i]=c
```
d0={2}
```
p0.append(c)
```
p0={3}
'''
        IF_statement_1_else='''
2.1.1 IF statement
```
if i not in d0:
```
i={0}
d0={1}
i in d0
do not enter
```
else:
    p0.append(d0[i])
```
d0[i]={2}
p0={3}
'''
        iteration_2_1_do_not_enter='''
2.1 One iteration
```
while pattern:
```
pattern={0}
False
do not enter'''
        iteration_2_2_enter='''
2.2 One iteration
```
while words:
```
words={0}
True
enter'''
        iteration_2_2_inside='''
```
w=words.pop(0)
```
w={0}
```
d={1}
p=[]
c=0
w_list=[x for x in w]
```
w_list={2}
'''
        iteration_2_2_1_enter='''
2.2.1 One iteration
```
while w_list:
```
w_list={0}
True
enter'''
        iteration_2_2_1_inside='''
```
z=w_list.pop(0)
```
z={0}
```
'''
        IF_statement_2_if='''
2.2.1.1 IF statement
```
if z not in d:
```
z={0}
d={1}
z not in d
enter'''
        IF_statement_2_if_inside='''
```
c+=1
```
c={0}+1={1}
```
d[z]=c
```
d={2}
```
p.append(c)
```
p={3}
'''
        IF_statement_2_else='''
2.2.1.1 IF statement
```
if z not in d:
```
z={0}
d={1}
z in d
do not enter
```
else:
    p.append(d[z])
```
d[z]={2}
p={3}
'''
        iteration_2_2_1_do_not_enter='''
2.2.1 One iteration
```
while w_list:
```
w_list={0}
False
do not enter'''
        iteration_2_2_do_not_enter='''
2.2 One iteration
```
while words:
```
words={0}
False
do not enter

So the answer is {1}

'''
        IF_statement_2_2_1_if='''
2.2.1 IF statement
```
if p==p0:
```
p={0}
p0={1}
p==p0
enter
```
r.append(w)
```
w={2}
r={3}
'''
        IF_statement_2_2_1_do_not_enter='''
2.2.1 IF statement
```
if p==p0:
```
p={0}
p0={1}
p!=p0
do not enter
'''

        input=question+data.format(words,pattern)+instruction+rule
        r=[]
        d0={}
        p0=[]
        c=0
        output=question+initialize.format(words,pattern,d0)
        while pattern:
            output+=iteration_2_1_enter.format(pattern)
            i=pattern.pop(0)
            output+=iteration_2_1_inside.format(i)              
            if i not in d0:
                output+=IF_statement_1_if.format(i,d0)
                c+=1
                d0[i]=c
                p0.append(c)
                output+=IF_statement_1_inside.format(c-1,c,d0,p0)
            else:
                p0.append(d0[i])
                output+=IF_statement_1_else.format(i,d0,d0[i],p0)
        output+=iteration_2_1_do_not_enter.format(pattern)
        while words:
            output+=iteration_2_2_enter.format(words)
            w=words.pop(0)
            d={}
            p=[]
            c=0
            w_list=[x for x in w]
            output+=iteration_2_2_inside.format(w,d,w_list)
            while w_list:
                output+=iteration_2_2_1_enter.format(w_list)
                z=w_list.pop(0) 
                output+=iteration_2_2_1_inside.format(z)           
                if z not in d:
                    output+=IF_statement_2_if.format(z,d)
                    c+=1
                    d[z]=c
                    p.append(c)
                    output+=IF_statement_2_if_inside.format(c-1,c,d,p)
                else:
                    p.append(d[z])
                    output+=IF_statement_2_else.format(z,d,d[z],p)
            output+=iteration_2_2_1_do_not_enter.format(w_list)

            if p==p0:                 
                r.append(w)
                output+=IF_statement_2_2_1_if.format(p,p0,w,r)
            else:
                output+=IF_statement_2_2_1_do_not_enter.format(p,p0)
        output+=iteration_2_2_do_not_enter.format(words,r)
        return {"input":input,"output":output,"answer":r}
    
#test code
s=Dataset_Generator()
a,b=s.gen_data_form_len(5)
print(s.rfft_IO(a,b)['output'])