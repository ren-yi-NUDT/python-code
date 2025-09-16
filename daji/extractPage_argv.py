# 本程序提取pdf文件指定页面组成新的pdf文件

import PyPDF2

import sys

pdfFileName = sys.argv[1]
pages = sys.argv[2]

infile = open(pdfFileName, 'rb') # 创建输入文件流
indata  = PyPDF2.PdfFileReader(infile)       # 创建PdfFileReader对象
outdata  = PyPDF2.PdfFileWriter()   # 创建PdfFileWriter对象

pages = [int(page) for page in pages.split(',')]

for page in pages:
    outdata.addPage(indata.getPage(page-1))  # 提取页面，注意页面参数从0开始（而我们平常说书的第几页是从1开始的）

outfile = open('提取页面.pdf', 'wb') # 创建输出文件流
outdata.write(outfile)  # 输出到指定输出文件

infile.close()   # 关闭打开的文件
outfile.close()  # 关闭打开的文件
