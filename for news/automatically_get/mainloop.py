# coding=utf-8
import requests
import get_content
import time
import random

def dayly_news(news_type,cnt=30):
    """
    每日新闻:news_type	支持类型top(推荐,默认)guonei(国内)guoji(国际)yule(娱乐)tiyu(体育)junshi(军事)keji(科技)caijing(财经)youxi(游戏)qiche(汽车)jiankang(健康)
    """
    url = f'http://v.juhe.cn/toutiao/index?type={news_type}&page=1&page_size=30&is_filter=0&key=cb53bd41a74ef445a2d1b7fcfebe6fa0'
    resp = requests.get(url=url)
    with open('texts/title.txt', 'a+', encoding='utf-8') as fin:
        fin.write(news_type + ' 新闻 ' + '\n')
        fin.write('\n')
    t = eval(resp.text)
    try:
        for i in range(cnt):
            s = t.get('result').get('data')[i].get('title')
            # i = i + 1
            with open('texts/title.txt', mode='a+', encoding='utf-8') as fin:
                fin.write(str(i+1) + '.' + s + '\n')
    except Exception as e:
        print(e)
    finally:
        with open('texts/title.txt', mode='a+', encoding='utf-8') as fin:
            fin.write('\n')
    for i in range(cnt):
        url_son=t.get('result').get('data')[i].get('url')
        clean_url = url_son.replace("\\/", "/").replace("\\/", "/") 
        filename=f"texts/{t.get('result').get('data')[i].get('title')}.txt"

        content=get_content.get_content(clean_url)
        get_content.write_into(content,filename)
        time.sleep(random.uniform(3, 5)) #随机等待3-5秒
        print(f"第{i+1}条新闻已获取")


if __name__ == '__main__':
    with open('texts/title.txt', 'w', encoding='utf-8') as fin:
        fin.write('每日新闻' + '\n')
    dayly_news('top')
    dayly_news('guonei')
    dayly_news('guoji')