from uuid import UUID

from ..models.product import Product
from ..repositories.product_repository import ProductRepository


def validate_quantity(quantity: object) -> None:
    if type(quantity) is not int:
        raise TypeError("Quantity must be an integer.")
    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")


class CartItem:
    def __init__(self, product: Product, quantity: int) -> None:
        validate_quantity(quantity)
        self.product = product
        self.quantity = quantity


class CartService:
    def __init__(self, product_repository: ProductRepository) -> None:
        self._product_repository = product_repository
        self._items: dict[UUID, CartItem] = {}

    def add_product(self, product_id: UUID, quantity: int = 1) -> None:
        validate_quantity(quantity)
        product = self._product_repository.get_product_by_id(product_id)
        if product is None:
            raise ValueError(f"Product with ID {product_id} does not exist.")

        item = self._items.get(product_id)

        new_quantity = quantity if item is None else item.quantity + quantity
        if new_quantity > product.quantity:
            raise ValueError("Requested quantity exceeds available stock.")

        if item is None:
            self._items[product_id] = CartItem(product=product, quantity=new_quantity)
        else:
            item.quantity = new_quantity

    def remove_product(self, product_id: UUID) -> bool:
        return self._items.pop(product_id, None) is not None

    def change_quantity(self, product_id: UUID, quantity: int) -> None:
        validate_quantity(quantity)
        item = self._items.get(product_id)
        if item is None:
            raise KeyError(f"Product with ID {product_id} is not in the cart.")
        if quantity > item.product.quantity:
            raise ValueError("Requested quantity exceeds available stock.")

        item.quantity = quantity

    def calculate_total_price(self):
        return sum(item.product.price * item.quantity for item in self._items.values())

    def get_items(self) -> list[CartItem]:
        return list(self._items.values())

    def clear(self) -> None:
        self._items.clear()
