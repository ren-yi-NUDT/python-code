import zipfile

# 尝试用给定的密码解压，解压成功则输出找到的密码；否则跳过
def trypassword(zipFile, password):
    zipFile.extractall(pwd=bytes(password, 'ascii'))  # 需要将str类型转为bytes类型
    print("！找到的解压密码是：" + password)   # 输出找到的密码
    
def main():

    zipFile = zipfile.ZipFile("noname.zip", 'r')  # 新建ZipFile对象
    password = '294168'  # 直接用已知的密码解压

    trypassword(zipFile, password)

    zipFile.close() # 关闭文件

main()
