from datetime import datetime
from database import Base
from sqlalchemy import Text, String, Column, Integer, DateTime, ForeignKey, Numeric, Enum
from sqlalchemy.orm import relationship


class Product(Base):
    __tablename__ = 'product'

    id = Column(Integer, primary_key=True)
    title = Column(String(20))
    desc = Column(Text, nullable=False)
    price = Column(Numeric(10, 2))
    created_at = Column(DateTime, default=datetime.now)
    user_id = Column(ForeignKey('user.id'))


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
    card_id = Column(ForeignKey('card.id'))
    product_id = Column(ForeignKey('product.id'))
    quantity = Column(Integer)

    card = relationship('Card', back_populates='items')


class Order(Base):
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey('user.id'))
    status = Column(Enum('new', 'in_progress', 'done', name='order_status'), default='new')

    items_order = relationship('OrderItem', back_populates='order')
    user = relationship('User', back_populates='order')


class OrderItem(Base):
    __tablename__ = 'order_item'
    id = Column(Integer, primary_key=True)
    order_id = Column(ForeignKey('order.id'))
    product_id = Column(ForeignKey('product.id'))
    quantity = Column(Integer)

    order = relationship('Order', back_populates='items_order')
    product = relationship('Products')
