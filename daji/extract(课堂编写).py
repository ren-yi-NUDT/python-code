
import PyPDF2

from optparse import OptionParser

myparser = OptionParser()
myparser.add_option('-f', '-F', '--file', dest='fileName', type='string')
myparser.add_option('-p', '-P', '--page', dest='page', type='string')
myparser.add_option('-o', '-O', '--out', dest='out', type='string', default='提取结果.pdf')

(option, arg) = myparser.parse_args()

pdfFileName = option.fileName
pageStr = option.page
pages = [int(e) for e in pageStr.split(',')]
out = option.out

infile = open(pdfFileName, 'rb') # 创建输入文件流
indata  = PyPDF2.PdfFileReader(infile, strict=False)       # 创建PdfFileReader对象
outdata  = PyPDF2.PdfFileWriter()   # 创建PdfFileWriter对象

for page in pages:
    pagedata = indata.getPage(page-1)
    outdata.addPage(pagedata)  # 提取页面，注意页面参数从0开始（而我们平常说书的第几页是从1开始的）

outfile = open(out, 'wb') # 创建输出文件流
outdata.write(outfile)  # 输出到指定输出文件

infile.close()   # 关闭打开的文件
outfile.close()  # 关闭打开的文件
