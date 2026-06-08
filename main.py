import uvicorn
from fastapi import FastAPI
from myproject.api import users, review, category, subcategory, product,product_image,auth
from myproject.admin.setup import setup_admin


shop_app = FastAPI(debug=True, title="Store Project")
shop_app.include_router(users.user_router)
shop_app.include_router(subcategory.subcategory_router)
shop_app.include_router(review.review_router)
shop_app.include_router(product.product_router)
shop_app.include_router(category.category_router)
shop_app.include_router(product_image.img_router)
shop_app.include_router(auth.auth_router)
setup_admin(shop_app)

if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8000)