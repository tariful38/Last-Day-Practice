from fastapi import APIRouter, status
from service.product_service import ProductsService
from util.schema import ProductCreate, ProductUpdate

router = APIRouter(prefix="/product",tags=["product"])


@router.get("", status_code=status.HTTP_200_OK)
def get_product():
    service = ProductsService()
    return service.get_all_products()

@router.get("/{product_code}", status_code=status.HTTP_200_OK)
def get_product(product_code: str):
    service = ProductsService()
    return service.get_product_by_code(product_code)

@router.post("", status_code=status.HTTP_201_CREATED)
def create_product(product_create: ProductCreate):
    service = ProductsService()
    service.add_product(product_create)

@router.patch("/{product_code}", status_code=status.HTTP_200_OK)
def update_product(product_code: str,product_update: ProductUpdate):
    service = ProductsService()
    service.update_product(product_code, product_update)

@router.delete("/{product_code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_code: str):
    service = ProductsService()
    service.delete_product(product_code)
