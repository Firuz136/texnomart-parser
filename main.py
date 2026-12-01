import requests
from time import time
import os
from base import Base
from mixin import CharsMixin
from database import Database


class TexnomartStore(Base, CharsMixin, Database):
    def __init__(self):
        Base.__init__(self)
        Database.__init__(self)



    def categoriesParsing(self):
        html = self.get_html(self.url)
        soup = self.get_soup(html)
        category_name = soup.find('div', class_='row row-small')
        list_categories = category_name.find_all('a', class_='main__categories_item')
        for cat in list_categories:
            cat_name = cat.find('span').get_text(strip=True)
            cat_link = cat.get('href')
            # Пропускаю потому что у них нету фотографии
            if cat_name == 'Телевизоры Hisense' or cat_name == 'Телевизоры TCL':
                continue
            print(cat_name, cat_link)
            try:
                os.mkdir(f'media_tv/{cat_name}')
            except:
                pass
            self.save_category(cat_name)
            self.product_parsing(cat_name, cat_link)


    def product_parsing(self, cat_name, cat_link):
        html = self.get_html(cat_link)
        soup = self.get_soup(html)
        product_catalog = soup.find('div', class_='products__container')
        list_products = product_catalog.find_all('div', class_='product__item product__has-sale')
        cat_id = self.get_cat_id(cat_name)
        for product in list_products:
            product_name = product.find('span', itemprop='name').get_text(strip=True)
            product_link = product.find('a', class_='product__name product__margin').get('href')
            price = product.find('span', class_='num').get_text(strip=True)
            photo = product.find('img', class_='lozad').get('data-src')
            print(product_name, product_link, price)
            print(photo)

            response = requests.get(photo, headers=self.headers)
            response.raise_for_status()
            photo_name = photo.split('/')[-1]
            patch = f'media_tv/{cat_name}/{photo_name}'
            try:
                with open(patch, 'wb') as file:
                    file.write(response.content)
            except:
                pass


            char_soup = self.get_soup(self.get_html(product_link))
            product_chars = self.chars_parsing(char_soup)
            self.save_product_data(product_name, price, patch, product_chars, cat_id)



def start_parsing():
    parser = TexnomartStore()
    start_time = time()
    parser.categoriesParsing()
    end_time = time()
    print(f'Парсинг выполнился за {round(end_time - start_time, 2)} секунд')


start_parsing()