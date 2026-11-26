from sqlalchemy import Column, Integer, String

from db import base

class Products(base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))
    code = Column(String(100), unique=True)
    price = Column(Integer)
    category = Column(String(100))