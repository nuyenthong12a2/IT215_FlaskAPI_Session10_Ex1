from fastapi import FastAPI , HTTPException , status ,Depends  
from pydantic import BaseModel
from sqlalchemy import create_engine,Column,Integer,String,Float 
from sqlalchemy.orm import declarative_base,sessionmaker,Session 

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/ecommerce_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()

class ProductModel(Base):
    __tablename__ = "products"
    id = Column(Integer,primary_key=True,index=True)
    sku = Column(String(50),unique=True,nullable=False)
    name = Column(String(55),nullable=False)
    price = Column(Float,nullable=False)
Base.metadata.create_all(bind=engine)

class ProductCreate(BaseModel):
    sku:str
    name:str 
    price:float 
app = FastAPI(title= "Bài tập về nhà số 1")

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()

@app.post("/products")
def create_product(product:ProductCreate):
    db = SessionLocal()
    
    new_product = ProductModel(
        sku = product.sku,
        name= product.name,
        price=product.price
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return {
        "message":"Product prepared successfully",
        "data":{"sku":product.sku,"name":product.name}
    }