from uuid import UUID

from ..models.product import Product


class ProductRepository:
    def __init__(self) -> None:
        self._products: dict[UUID, Product] = {}

    def add_product(self, product: Product) -> None:
        if product.id in self._products:
            raise ValueError(f"Product with ID {product.id} already exists.")

        self._products[product.id] = product

    def get_product_by_id(self, product_id: UUID) -> Product | None:
        return self._products.get(product_id)

    def get_all_products(self) -> list[Product]:
        return list(self._products.values())

    def delete_product(self, product_id: UUID) -> bool:
        return self._products.pop(product_id, None) is not None
