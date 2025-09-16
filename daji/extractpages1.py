# 本程序通过命令行参数输入pdf文档及需要提取的页面

import PyPDF2, optparse

localparser = optparse.OptionParser()
(options, args) = localparser.parse_args()
fileName = args[0]  # 指令后的第一个参数约定为文件名
pagestring = args[1] # 逗号间隔开的一组页码，字符串
# 下面对于输入的页面参数值先根据','切分，之后对每个字串清理前后空格或TAB符，在转换为int页码，并减1（内部页码从0开始）
pages = [int(page.strip())-1 for page in pagestring.split(',')]  # 分离出需要提取的页面

print(fileName, pagestring)

infile = open(fileName,'rb')  #  创建文件流
indata  = PyPDF2.PdfFileReader(infile) # 创建PdfFileReader对象
outfile = open('页面提取自 - %s.pdf'%fileName, 'wb') # 创建输出文件流
outdata  = PyPDF2.PdfFileWriter() # 创建PdfFileWriter对象

for page in pages:
    
    outdata.addPage(indata.getPage(page).rotateClockwise(90))  # 页面提取并加入输出数据中

outdata.write(outfile)  # 输出到指定输出文件

infile.close()   # 关闭打开的文件
outfile.close()  # 关闭打开的文件
