import bs4
import requests


KEYWORDS = ['дизайн', 'фото', 'web', 'python', 'ии']
states = []
response = requests.get('https://habr.com/ru/articles')
soup = bs4.BeautifulSoup(response.text, features='lxml')
articles_block = soup.select_one('div.tm-articles-list')
articles_list = articles_block.select('article.tm-articles-list__item')
for article in articles_list:
    title_info = article.select_one('h2.tm-title.tm-title_h2')
    art_ref = 'https://habr.com' + title_info.select_one('a')['href']
    page_response = requests.get(art_ref)
    page_soup = bs4.BeautifulSoup(page_response.text, features='lxml')
    title = page_soup.select_one('p').text
    for word in KEYWORDS:
        if word in title.lower():
            art_date = article.select_one('time')['title']
            art_title = title_info.text
            states.append([art_date, art_title,art_ref])
print(states)

