from typing import List
class Solution:
    def test_sortPeople(self):
        '''
        test method
        '''
        names = [["Mary","John","Emma"],["Alice","Bob","cob"],["Bob","Alice","Dob"],["Alice","Bob","Charry"]]
        heights = [[180,165,170],[155,180,175],[185,180,150],[155,180,166]]
        import random
        a=random.randint(0,3)
        return self.sortPeople(names[a],heights[a])

    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        '''
        return rfft input-output of given data
        '''
        question='''Q:A list of names and heights are given.Figure out the order of names by their heights.\n'''
        data='''names={0}\nheights={1}\n'''
        instruction='''Follow the given rule to solve this problem.\nrule:'''
        rule='''
def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
    name_heights=[]
    name_new=[]
    iteration_time=0
    while iteration_time<len(names):
        name_heights+=[[-heights[iteration_time],names[iteration_time]]]
        iteration_time+=1
    name_heights.sort()
    iteration_time_1=0
    while iteration_time_1<len(names):
        name_height=name_heights.pop(0)
        name_new.append(name_height[1])
        iteration_time_1+=1
    return name_new
'''
        input=question+data.format(names,heights)+instruction+rule
        
        name_heights=[]
        name_new=[]
        iteration_time=0
        iteration_time_1=0
        initialize='''
1.Initialize name,heights,name_heights,name_new,iteration_time,iteration_time_1
```
name={0}
heights={1}
name_heights=[]
name_new=[]
iteration_time=0
iteration_time_1=0
```
2.Main loops
'''
        output=question+initialize.format(names,heights)
        iteration_2_1_enter='''
2.1 One iteration
```
while iteration_time<len(names):
```
iteration_time={0}
len(names)={1}
iteration_time<len(names)
enter
'''
        iteration_2_1_enter_inside_1='''
```
name_heights+=[[-heights[iteration_time],names[iteration_time]]]
```
name_heights={0}
```
iteration_time+=1
```
iteration_time={2}+1={1}
'''
        iteration_2_1__do_not_enter='''
2.1 One iteration
```
while iteration_time<len(names):
```
iteration_time={0}
len(names)={1}
iteration_time=len(names)
do not enter
```
name_heights.sort(reverse=True)
```
name_heights={2}

'''
        iteration_2_2_enter='''
2.2 One iteration
```
while iteration_time_1<len(names):
```
iteration_time_1={0}
len(names)={1}
iteration_time_1<len(names)
enter
'''
        iteration_2_2_enter_inside_1='''
```
name_height=name_heights.pop(0)
```
name_height={0}
```
name_new.append(name_height[1])
```
name_new={1}
```
iteration_time_1+=1
```
iteration_time_1={3}+1={2}
'''
        iteration_2_2_do_not_enter='''
```
while iteration_time_1<len(names):
```
iteration_time_1={0}
len(names)={1}
iteration_time_1=len(names)
do not enter

So the answer is {2}
'''



        while iteration_time<len(names):
            output+=iteration_2_1_enter.format(iteration_time,len(names))
            name_heights+=[[heights[iteration_time],names[iteration_time]]]
            iteration_time+=1
            output+=iteration_2_1_enter_inside_1.format(name_heights,iteration_time,iteration_time-1)
        name_heights.sort(reverse=True)
        output+=iteration_2_1__do_not_enter.format(iteration_time,len(names),name_heights)
        while iteration_time_1<len(names):
            output+=iteration_2_2_enter.format(iteration_time_1,len(names))
            name_height=name_heights.pop(0)
            name_new.append(name_height[1])
            iteration_time_1+=1
            output+=iteration_2_2_enter_inside_1.format(name_height,name_new,iteration_time_1,iteration_time_1-1)
        output+=iteration_2_2_do_not_enter.format(iteration_time_1,len(names),name_new)
        return {"input":input,
                "output":output}


if __name__ == '__main__':
    solution = Solution()
    print(solution.test_sortPeople()["output"])

    