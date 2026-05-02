from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

# ESKI: 'postgresql://postgres:123@localhost:5432/fauth_db'
# YANGI: 'localhost' o'rniga 'db' yozamiz
engine = create_engine('postgresql://postgres:123@db:5432/fauth_db', echo=True)

Base = declarative_base()
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()