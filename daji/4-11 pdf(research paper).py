# 本程序提取学术论文中的标题、作者、关键词和最后一次修改日期：

import PyPDF2

infile = open('ICSE2014.pdf', 'rb')  # 一篇我发在软件工程顶级会议上的论文
pdf = PyPDF2.PdfFileReader(infile) # 创建PdfFileReader对象
pdfInfo = pdf.getDocumentInfo()    # 读取文档元信息

# print(pdfInfo, '\n')  # 先看一看信息包含些什么内容

# 根据要求的属性提取相应的信息：
attributes = ['/Title', '/Author', '/Keywords', '/ModDate'] # 文档信息的属性名称
attributeShow = ['标题', '作者', '关键词', '最后一次修改日期'] # 相应属性希望显示为汉字表示
attributeWithValue = {} # 用于存放提取的各属性-值对
for attr, show in zip(attributes, attributeShow):
    attributeWithValue[show] = pdfInfo[attr]
# 修改一下最后一次修改日期的值：
attributeWithValue[attributeShow[3]] = attributeWithValue[attributeShow[3]][2:6]+'年' \
                   +attributeWithValue[attributeShow[3]][6:8]+'月'\
                   +attributeWithValue[attributeShow[3]][8:10]+'日'

# 输出结果：
print('学术论文ICSE2014.pdf的信息如下：' )
for attr in attributeWithValue:
    print(attr +': '+attributeWithValue[attr])

infile.close() # 关闭文档
