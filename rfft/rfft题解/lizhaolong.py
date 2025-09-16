import random
from typing import List


class Solution:
    def random_generate(self):
        candies = random.randint(1, 10 ^ 9)
        num_people = random.randint(1, 1000)
        return candies, num_people

    def distributeCandies(self, candies: int, num_people: int) -> List:
        '''
        return rfft input_output
        '''
        question = "Q:There are candies and people. Every time, a person can get candies. The person who get the last candies is the winner. Now, given the candies and people, please work out the distribution of candies\n"
        data = "The given candies is {}, the given people is {}\n"
        instruction = "Follow the given rule to solve the question.\nrule: "
        rule = '''
def distributeCandies(self, candies: int, num_people: int) -> List[int]:
    result = [0] * num_people
    current_give = 1
    person = 0
    while candies > 0:
        if candies >= current_give:
            result[person] += current_give
            candies -= current_give
        else:
            result[person] += candies
            candies = 0

        person = (person + 1) % num_people
        current_give += 1
    return result
'''
        input = question + data.format(candies, num_people) + instruction + rule
        result = [0] * num_people
        current_give = 1
        person = 0
        initialize = '''
1.Initialize result,current_give,person
```
result=[0]*num_people
current_give=1
person=0
```
result={}
2.Main loops
'''
        output = initialize.format(result)
        iteration_2_1_enter = '''
2.1 One iteration
```
while candies>0:
```
candies={0}
enter
'''
        iteration_2_1_do_not_enter = '''2.1 One iteration
```
while candies<=0:

```
candies={0}
do not enter
```
else:
```
So the answer is no
'''
        IF_statement_1_if = '''
```
if candies>=current_give:
```
candies={0}
current_give={1}
candies>=current_give
enter
```
result[person]+=current_give
```
result[person]={2}
```
candies-=current_give
```
candies={3}
'''
        IF_statement_1_else = '''
```

if candies<current_give:
```
candies={0}
current_give={1}
candies<current_give
do not enter
'''
        IF_statement_2_if = '''
```
if candies<current_give:
```
candies={0}
current_give={1}
candes<current_give
enter
```
result[person]+=candies
```
result[person]={2}
```
candies=0
'''
        IF_statement_2_else = '''
        if candies<current_give:
```
candies={0}
current_give={1}
candies<current_give
do not enter
'''

        while candies > 0:
            output += iteration_2_1_enter.format(candies)
            if candies >= current_give:
                result[person] += current_give
                candies -= current_give
                output += IF_statement_1_if.format(candies, current_give, num_people, result[person])
            else:
                result[person]
                candies = 0
                output += IF_statement_1_else.format(candies, current_give)
                return {"input": input,
                        "output": output}
            if person == num_people - 1:
                person = 0
                current_give += 1
                output += IF_statement_2_if.format(candies, current_give)
            else:
                person += 1
                output += IF_statement_2_else.format(candies, current_give)
            output += iteration_2_1_do_not_enter.format(candies)
            return {"input": input,
                    "output": output}


# test code
solution = Solution()
candies, num_people = solution.random_generate()
print(solution.distributeCandies(candies, num_people)["output"])



