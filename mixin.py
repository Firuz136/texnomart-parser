
class CharsMixin:

    def chars_parsing(self, soup):
        chars = ''
        configuration = soup.find('div', class_='productView__features')
        items = configuration.find_all('div', class_='features__item')
        for item in items:
            left = item.find('span').get_text(strip=True)
            right = item.find('div', class_='features__value').get_text(strip=True)
            chars += f'{left}: {right}\n'

        chars += '\n'

        return chars





