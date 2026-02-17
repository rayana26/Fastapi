from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime

class UserProfileSchema(BaseModel):
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    password:str
    age:int
    phone_number: Optional[str]

class UserProfileOutSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    age:int
    phone_number: Optional[str]
    status:StatusChoices
    date_register:date

class Login(BaseModel):
    username: str
    password: str

class CategorySchema(BaseModel):
    category_img:str
    category_name:str

class CategoryOutSchema(BaseModel):
    id:int
    category_img:str
    category_name:str

class SubCategoryOutSchema(BaseModel):
    id:int
    subcategory_name:str
    category_id:int

class SubCategorySchema(BaseModel):
    subcategory_name:str
    category_id:int

class ProductShema(BaseModel):
    subcategory_id:int
    product_name:str
    price:int
    article_number:int
    description:str
    product_type:bool
    video:str
    created_date:datetime

class ProductOutShema(BaseModel):
    id:int
    subcategory_id:int
    product_name:str
    price:int
    article_number:int
    description:str
    product_type:bool
    video:str
    created_date:datetime

class ProductImageSchema(BaseModel):
    image:str
    product_id:int

class ProductImageOutSchema(BaseModel):
    id:int
    image:str
    product_id:int

class ReviewSchema(BaseModel):
    product_id:int
    user_id:int
    stars:int
    comment:str
    created_date:datetime

class ReviewOutSchema(BaseModel):
    id:int
    product_id:int
    user_id:int
    stars:int
    comment:str
    created_date:datetime



