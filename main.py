from fastapi import FastAPI
from database import Base, engine
from fastapi_jwt_auth2 import AuthJWT
from users.router import router as user_router
# from users.schemas import Settings

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router=user_router)


#
# @AuthJWT.load_config
# def get_config():
#     return Settings()


@app.get('/')
def test():
    return {'message': True}