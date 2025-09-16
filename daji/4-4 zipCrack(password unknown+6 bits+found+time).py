# 本程序通过野蛮搜索的方式破解一个zip文件密码
# 已知信息：密码是六位数字

import zipfile
import time

# 尝试用给定的密码解压，解压成功则输出找到的密码；否则跳过
def trypassword(zipFile, password):
    found = False  # 密码是否找到的标记位
    try:
        zipFile.extractall(pwd=bytes(password, 'ascii'))  # 需要将str类型转为bytes类型
        print("！找到的解压密码是：" + password)   # 输出找到的密码
        found = True
    except:
        pass
    return found

def main():

    start = time.time()
    zipFile = zipfile.ZipFile("noname.zip", 'r')  # 根据文件名字符串创建ZipFile对象
    N = 10**6 # 六位数密码，所以最大不超过10**6

    found = False
    for number in range(N):
        if not found:
            password = '%06d' %number  # 将数字转换为字符串，可能前面需要补前0
            found = trypassword(zipFile, password) # 尝试用指定密码解压
        else:
            break  # 退出循环
    print('破解耗时：%.1f秒' %(time.time()-start))

    zipFile.close()  # 关闭文件
    return True

if __name__ == '__main__':
    main()
