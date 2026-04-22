from fastapi import APIRouter, Depends, status
from fastapi_jwt_auth2 import AuthJWT
from database import get_db
from orders.schema import CardItemSchema, CardItemUpdateSchema
from sqlalchemy.orm import Session
from fastapi.exceptions import HTTPException
from users.models import User
# Products modeli import qilinishi shart
from orders.models import Product
from orders.models import Order, OrderItem, CardItem, Card

router = APIRouter(
    prefix="/order",
    tags=["order"],
)


@router.post('/add_card/{product_id}')
def add_card(product_id: int, data: CardItemSchema, db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    try:
        Authorize.jwt_required()
        current_user_email = Authorize.get_jwt_subject()


        user = db.query(User).filter(User.email == current_user_email).first()
        if not user:
            raise HTTPException(detail="User not found", status_code=status.HTTP_404_NOT_FOUND)


        card = db.query(Card).filter(Card.user_id == user.id).first()
        if not card:
            card = Card(user_id=user.id)
            db.add(card)
            db.commit()
            db.refresh(card)


        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise HTTPException(detail="Product not found", status_code=status.HTTP_404_NOT_FOUND)

        product_card = db.query(CardItem).filter(CardItem.card_id == card.id, CardItem.product_id == product.id).first()

        if product_card:
            product_card.quantity += data.quantity
            db.commit()
            response_data = {
                'status': status.HTTP_200_OK,
                'message': 'Mahsulot soni yangilandi'
            }
        else:
            item = CardItem(card_id=card.id, product_id=product.id, quantity=data.quantity)
            db.add(item)
            db.commit()
            db.refresh(item)
            response_data = {
                'status': status.HTTP_201_CREATED,
                'message': 'Mahsulot qoshildi'
            }

        return response_data

    except Exception as e:

        raise HTTPException(detail=str(e), status_code=status.HTTP_400_BAD_REQUEST)


@router.get('/my-card')
def get_my_card(db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    try:
        Authorize.jwt_required()
        current_user_id= Authorize.get_jwt_subject()

        user = db.query(User).filter(User.email == current_user_id).first()
        if not user:
            raise HTTPException(detail="User not found", status_code=status.HTTP_404_NOT_FOUND)


        card = db.query(Card).filter(Card.user_id == user.id).first()

        if not card:
            return {
                'status': status.HTTP_200_OK,
                'message': 'Savat bosh',
                'count': 0,
                'data': []
            }


        items = db.query(CardItem).filter(CardItem.card_id == card.id).all()

        return {
            'status': status.HTTP_200_OK,
            'message': 'Savatdagi mahsulotlar',
            'count': len(items),
            'data': items
        }

    except Exception as e:
        raise HTTPException(detail=str(e), status_code=status.HTTP_400_BAD_REQUEST)


@router.put('/update-card/{product_id}')
def update_card(product_id: int, data: CardItemUpdateSchema, db: Session = Depends(get_db),
                Authorize: AuthJWT = Depends()):

    try:
        Authorize.jwt_required()
        current_user_id = Authorize.get_jwt_subject()

        user = db.query(User).filter(User.email == current_user_id).first()
        if not user:
            raise HTTPException(detail="User not found", status_code=404)


        card = db.query(Card).filter(Card.user_id == user.id).first()
        if not card:
            raise HTTPException(detail="Savat topilmadi", status_code=404)


        product_card = db.query(CardItem).filter(
            CardItem.card_id == card.id,
            CardItem.product_id == product_id
        ).first()

        if not product_card:
            raise HTTPException(detail="Mahsulot savatda mavjud emas", status_code=404)


        product_card.quantity = data.quantity
        db.commit()
        db.refresh(product_card)

        return {
            'status': status.HTTP_200_OK,
            'message': 'Mahsulot miqdori yangilandi',
            'data': product_card.quantity
        }

    except Exception as e:
        raise HTTPException(detail=str(e), status_code=status.HTTP_400_BAD_REQUEST)





