import PyPDF2

filename = 'ANONOPS_The_Press_Release.pdf'  # 指定文件名

pdf = PyPDF2.PdfFileReader(filename)    # 创建PdfFileReader对象
pdfinfo = pdf.getDocumentInfo()    # 读取文档元信息

print(pdfinfo)  # 字典格式数据

# 输出文档元信息：
print('\n文件ANONOPS_The_Press_Release.pdf的元信息如下：')
for element in pdfinfo:
    print(element.strip('/') + ' : ' + pdfinfo[element])

print('\n')
