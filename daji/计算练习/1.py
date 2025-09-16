'''
1.有一种加密方法，该方法将需要加密的对象转换为一个整数矩阵，再通过循环移位加以变换，之后再转换回一个新的对象用于信息传递。
请你编写函数rotate(M)，其中参数M表示一个整数矩阵（用二维列表表示，比如：一个4行3列的矩阵[[1, 1, 0], [2, 3, 1], [2, 3, 5], [0, 3, 4]]）
，函数rotate对矩阵M的每一行在本行内向右进行循环移位运算，本行的所有元素的和就是向右循环移位的偏移量，函数返回经过移位的新矩阵。
'''
import copy
def rotate(M):
    for list1 in M:
        list2=copy.deepcopy(list1)
        offset=sum(list1)%len(list1)
        for j in range(len(list1)):
            list1[j]=list2[(j+offset)%len(list1)]
    return M
#test
print(rotate([[1, 1, 0], [2, 3, 1], [2, 3, 5], [0, 3, 4]]))
            
            





