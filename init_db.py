from database import Base, engine
from users.models import User
from orders.models import Order, OrderItem, Card, CardItem
Base.metadata.create_all(bind=engine)