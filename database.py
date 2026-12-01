import sqlite3


class Database:
    def __init__(self):
        self.db = sqlite3.connect('texnomart.db')
        self.cursor = self.db.cursor()
        self.create_table_category()
        self.create_table_products()

    def create_table_category(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cat_name TEXT UNIQUE    
        )
        ''')
        self.db.commit()

    def create_table_products(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INTEGER,    
            photo TEXT UNIQUE,
            chars TEXT,
            cat_id INTEGER REFERENCES categories(id)
        )
        ''')
        self.db.commit()

    def save_category(self, cat_name):
        self.cursor.execute('''
        INSERT OR IGNORE INTO categories(cat_name) VALUES (?)
        ''', (cat_name,))
        self.db.commit()

    def get_cat_id(self, cat_name):
        self.cursor.execute('''
        SELECT id FROM categories WHERE cat_name=?
        ''', (cat_name,))
        cat_id = self.cursor.fetchone()[0]
        return cat_id

    def save_product_data(self, *args):
        self.cursor.execute('''
        INSERT OR IGNORE INTO products(name, price, photo, chars, cat_id)
            VALUES (?, ?, ?, ?, ?) 
        ''', args)
        self.db.commit()
