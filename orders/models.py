from datetime import datetime

from database import Base, engine
from sqlalchemy import Text, String, Column, Integer, DateTime, ForeignKey, Numeric
# from sqlalchemy_utils import Choice
from sqlalchemy.orm import relationship



class Products(Base):
    __tablename__ = 'product'

    id = Column(Integer, primary_key=True)
    title = Column(String(20))
    desc = Column(Text, nullable=False)
    price = Column(Numeric(10, 2))
    created_at = Column(DateTime, default=datetime.now)
    category = relationship('Category', back_populates='product')

    # order = relationship('Order', back_populates='products')
    user = relationship('User', back_populates='product')


class Card(Base):
    __tablename__ = 'card'
    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey('user.id'), unique=True)
    items = relationship('CardItem', back_populates='card')
    user = relationship('User', back_populates='card')

class CardItem(Base):
    __tablename__ = 'card_item'
    id = Column(Integer, primary_key=True)
    card_id = Column(ForeignKey('card.id'), unique=True)
    product_id = Column(ForeignKey('product.id'))
    quantity = Column(Integer)
    card = relationship('Card', back_populates='items')




class Order(Base):
    STATUS = (
        ("new", "New"),
        ("in progress", "In progress"),
        ("done", "Done"),



    )
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey('user.id'), unique=True)
    status = Column(Choice=STATUS, default='new')
    items_order =relationship('OrderItem', back_populates='order')
    user = relationship('User', back_populates='order')

class OrderItem(Base):
    __tablename__ = 'order_item'
    id = Column(Integer, primary_key=True)
    order_id = Column(ForeignKey('card.id'), unique=True)
    product_id = Column(ForeignKey('product.id'))
    quantity = Column(Integer)
    order = relationship('Order', back_populates='items_order')











