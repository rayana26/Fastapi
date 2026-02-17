from fastapi import APIRouter, HTTPException,Depends
from myproject.database.models import ProductImage
from myproject.database.schema import ProductImageSchema,ProductImageOutSchema
from myproject.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

img_router = APIRouter(prefix='/product_img', tags=['ProductImg CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@img_router.post('/', response_model=ProductImageSchema)
async def img_create(product_img: ProductImageSchema, db: Session = Depends(get_db)):
    img_db = ProductImage(**product_img.dict())
    db.add(img_db)
    db.commit()
    db.refresh(img_db)
    return img_db

@img_router.get('/', response_model=List[ProductImageOutSchema])
async def img_list(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()

@img_router.get('/{user_id}', response_model=ProductImageOutSchema)
async def img_detail(img_id:int,db: Session = Depends(get_db)):
    img_db = db.query(ProductImage).filter(ProductImage.id==img_id).first()
    if not img_db:
        raise HTTPException(detail={'We don`t have information'}, status_code=400)
    return img_db

@img_router.put('/{review_id}/', response_model=dict)
async def update_img(img_id:int,img: ProductImageSchema,
                      db: Session = Depends(get_db)):
    img_db = db.query(ProductImage).filter(ProductImage.id==img_id).first()
    if not img_db:
        raise HTTPException(detail={'We don`t have information'}, status_code=400)

    for img_key, img_value in img.dict().items():
        setattr(img_db,img_key, img_value)


    db.commit()
    db.refresh(img_db)
    return {'message': 'ProductImage change'}

@img_router.delete('/{review_id}/', response_model=dict)
async def delete_img(img_id:int,db: Session = Depends(get_db)):
    img_db = db.query(ProductImage).filter(ProductImage.id == img_id).first()
    if not img_db:
        raise HTTPException(detail={'We don`t have information'}, status_code=400)

    db.delete(img_db)
    db.commit()
    return {'message': 'ProductImage delete'}
