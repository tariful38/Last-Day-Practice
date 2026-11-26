from repository.product_repository import ProductRepository
from util.schema import ProductResponse, ProductCreate, ProductUpdate
from model.products import Products


class ProductsService:
    def __init__(self):
        self.repository = ProductRepository()

    def get_all_products(self):
        products =  self.repository.get_all_products()
        list_products = []
        for product in products:
            list_products.append(ProductResponse.model_validate(product))
        return list_products

    def get_product_by_code(self, product_code: str):
        product = self.repository.get_product_by_code(product_code)
        return ProductResponse.model_validate(product)

    def add_product(self, product: ProductCreate):
        product = Products(**product.model_dump())
        self.repository.add_product(product)

    def update_product(self,product_code: str, update_product : ProductUpdate):
        product = self.repository.get_product_by_code(product_code)
        if not product:
            raise Exception(f"Product with code {product_code} not found")

        update_data = update_product.model_dump(exclude_none=True, exclude_unset=True)
        for field, value in update_data.items():
            if hasattr(product, field):
                setattr(product, field, value)

        self.repository.update_product(product)

    def delete_product(self,product_code: str):
       self.repository.delete_product(product_code)

