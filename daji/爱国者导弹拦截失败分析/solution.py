import numpy as np
def ten_to_two(n=0.1)->list:
    ans=['0.']
    for i in range(24):
        n*=2
        if n>1:
           n-=1
           ans.append('1')
        else:
           ans.append('0')
    return ans

           
def two_to_ten(n:list)->int:
    ans=0   
    for i in range(1,len(n)):
        if n[i]=='1':
            ans+=2**-i
        elif n[i]=='0':
            pass
    return ans*10
        
#求长整数的位数
'''ans=two_to_ten(ten_to_two())
x=ans*10**200//2**24
error_sec_int200=10**200-x
error_sec_str=str(error_sec_int200)

print(error_sec_str[0:len(error_sec_str)-200]+'.'+error_sec_str[-200:])'''
print(7*24*3600*(1-two_to_ten(ten_to_two())),end=" 秒")

    



