# 本程序通过野蛮搜索的方式破解一个zip文件密码
# 基于字典方式：猜测密码存在一个文件中，一个密码一行

import zipfile, time, threading

# 由于要在线程间进行通讯，所以定义全局变量evt，所有线程均可见
evt = threading.Event()  # 线程事件，找到密码后通过该事件通知其它线程

# 尝试分管的一组密码
def trypasswords(zipFile, passwordlist):
    for password in passwordlist:
        if not evt.isSet():  # 如果有一个线程找到密码，就不再试其它密码了
            try:
                zipFile.extractall(pwd=bytes(password, 'ascii'))  # 需要将str类型转为bytes类型
                print("！找到的解压密码是：" + password)   # 输出找到的密码
                evt.set()  # 找到解压密码后通过事件evt通知其它所有进程
                break      # 找到解压密码后退出循环
            except:
                pass
        else:  # 事件为真，表明有线程已经找到密码
            break   # 退出循环，即后面没试完的都不试了
    return True 

def main():

    start = time.time()

    zipFile = zipfile.ZipFile("diary.zip", 'r')  # 根据文件名字符串创建ZipFile对象
    pwdFile = open("dictionary-1.txt")   # 密码字典，每行一个密码
    passwords = pwdFile.readlines()
    passwords = [e.strip() for e in passwords]

    threadcount = 6  # 线程数目
    for i in range(threadcount):
        passwordlist = [password.strip(' \n\t') for password in passwords[i::threadcount]] # 负责除以线程数thredcount余数为i的下标所对应的密码
        th = threading.Thread(target=trypasswords, args=(zipFile, passwordlist))
        th.start()  # 启动线程
        th.join()   # 主线程等待所有子线程退出

    print('破解耗时：%.1f秒' %(time.time()-start))

    zipFile.close()  # 关闭文件
    return True

if __name__ == '__main__':
    main()
