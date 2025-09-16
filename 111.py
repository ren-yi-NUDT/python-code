

my_python=3*"abc"
a="ccc"
print(my_python+a)
print(my_python)
'''变量类型： (1.int  2.float)都是数 3.str  #4.bool#'''
'''  int+float 合法   int*float=float '''
'''  python会自动将变量转换为合适类型'''
'''  字符串和数能运算'''
'''强制类型转换:  a=3   a1=str(a)   a1="3"     '''


'''print::
默认a,b都是字符串类型的变量 a='ac' b='bc'
print(a+b)  结果是  acbc
print(a,b)  结果是  ac bc  中间有空格(默认是空格)


print()有两个常用参数 分别是sep和end  sep是指分隔的值(print的逗号) end是指结尾(print结束后的输出)
print(a,b,sep='&')  结果是  ac&bc
print(a)
print(b)  
结果是 
ac  默认输出结束后的结束值是换行
bc
print(a,end='&&&')
print(b,end='&&&')
结果是    ac&&&bc
'''




#print括号里如果是变量，不需要加引号（加了引号，相当于把引号里的事物转换成字符串进行处理）
#print里面，数类和字符串不能放到一起
#想输出 '3abc'  a=3  b="abc"     //print(str(a)+b)