from db import session_local
from model.products import Products

class ProductRepository:
    def __init__(self):
        self.db = session_local()

    def add_product(self, product : Products):
        self.db.add(product)
        self.db.commit()

    def get_all_products(self):
        return self.db.query(Products).all()

    def get_product_by_code(self, code):
        return self.db.query(Products).filter(Products.code == code).first()

    def delete_product(self, code):
        self.db.query(Products).filter(Products.code == code).delete()

    def update_product(self, product : Products):
        self.db.merge(product)
        self.db.commit()