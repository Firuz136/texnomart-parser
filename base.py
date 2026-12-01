import requests
from bs4 import BeautifulSoup


class Base:
    def __init__(self):
        self.url = 'https://texnosklad.ru/catalog/Televizory-i-aksessuary'
        self.host = 'https://texnosklad.ru'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
        }

    def get_html(self, link):
        html = requests.get(link, headers=self.headers)
        try:
            return html.text
        except requests.HTTPError:
            return f'Произошла ошибка'

    def get_soup(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        return soup
