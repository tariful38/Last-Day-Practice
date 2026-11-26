from fastapi import FastAPI
from routers.product_controller import router as product_router
from model.products import Products
from db import base, engine


base.metadata.create_all(engine)
app = FastAPI(title="Product API")
app.include_router(product_router)