# 本程序模仿教材最后的indexes建立一些术语的页码索引

import PyPDF2

infile = open('教材.pdf','rb')  # 教材
indata  = PyPDF2.PdfFileReader(infile) # 创建PdfFileReader对象

attributes = ['os.chdir', 'os.listdir', 'os.makedirs', \
            'os.mkdir', 'os.pardir', 'os.path.isdir',\
            'os.path.isfile', 'os.path.join', 'os.path.split',  \
            'os.remove', 'os.rename', 'os.system']
indexes = [[] for each in attributes]
for pagenumber in range(indata.getNumPages()-12):  # 当前处理页的页码，最后12页是index自身内容（不统计在内）
    currentpage = indata.getPage(pagenumber)  # 获取当前页
    alltext = currentpage.extractText()
    for i in range(len(attributes)):
        if (alltext.find(attributes[i]) != -1):  # -1是没找到的标记，找到就返回了具体的开始下标
            indexes[i].append(pagenumber-33) # 如果该术语在当前页出现，则将页码加入该术语的索引中
            # 上面为什么减33：教材页码与正文页码需要映射一下（差了34页，还有页码需要从1开始，所以用33调整）

# 输出术语及相应的索引页码：
for i in range(len(attributes)):
    outStr = ''
    outStr += attributes[i]
    outStr += ' function, '
    for page in indexes[i]:
        outStr += str(page)
        outStr += ', '
    # print(outStr.strip(', '))
    outStr = outStr[:-2]
    print(outStr)
    
    # print(attributes[i] + ' function, ' +  str(indexes[i]).strip('[]')) # 将页码列表的前后[]去掉

infile.close()   # 关闭打开的文件
