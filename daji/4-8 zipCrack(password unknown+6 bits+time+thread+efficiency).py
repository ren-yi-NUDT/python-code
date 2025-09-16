# 本程序通过野蛮搜索的方式破解一个zip文件密码
# 已知信息：密码是六位数字

import zipfile, time, threading
import numpy as np
import matplotlib as plt

# 尝试分管的一组密码
def trypasswords(zipFile, passwordlist):
    for password in passwordlist:
        try:
            zipFile.extractall(pwd=bytes(password, 'ascii'))  # 需要将str类型转为bytes类型
            print("！找到的解压密码是：" + password)   # 输出找到的密码
        except:
            pass
    return True 

def main():

    zipFile = zipfile.ZipFile("noname.zip", 'r')  # 根据文件名字符串创建ZipFile对象
    N = 10**6 # 六位数密码，所以最大不超过10**6

    threadcounts = np.arange(10)+1  # 线程数目从1到10
    costs=[0]*len(threadcounts)
    for threadcount in threadcounts:
        start = time.time()
        for i in range(threadcount):
            passwordlist = ['%06d' %item for item in range(i, N, threadcount)] # 负责除以线程数threadcount余数为i的所有数
            th = threading.Thread(target=trypasswords, args=(zipFile, passwordlist))
            th.start()  # 启动线程
            th.join()   # 主线程等待所有子线程退出
        costs[threadcount-1]=time.time()- start
        print('%d线程数时，破解耗时：%.4f秒\n' %(threadcount, (time.time()-start)))
        time.sleep(500)

    zipFile.close()  # 关闭文件
    return True

if __name__ == '__main__':
    main()
