import requests
from bs4 import BeautifulSoup
def get_content(url):
    """
    获取网页内容
    :param url: 网页链接
    :return: 网页内容
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'  # 设置编码
    return response.text
def write_into(content, filename):
    """
    将内容写入文件
    :param content: 网页内容
    :param filename: 文件名
    """
    soup = BeautifulSoup(content, 'html.parser')
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(soup.get_text())
    
if __name__ == '__main__':
    url = 'https://mini.eastday.com/mobile/250623152222364771655.html'  # 替换为实际的网页链接
    context=get_content(url)
    write_into(context, 'texts/content.txt')



    #content = get_content(url)
    #soup = BeautifulSoup(content, 'html.parser')
    #with open('content.txt', 'w', encoding='utf-8') as f:
    #   f.write(soup.get_text())'''