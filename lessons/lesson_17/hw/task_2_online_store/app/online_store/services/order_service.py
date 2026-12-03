from typing import Any
from uuid import UUID

from ..models.order_status import OrderStatus
from ..repositories.product_repository import ProductRepository
from .cart_service import CartService
from .payment_service import PaymentService, PaymentStatus


class OrderService:
    def __init__(
        self, product_repository: ProductRepository, payment_service: PaymentService
    ) -> None:
        self._product_repository = product_repository
        self._payment_service = payment_service

    def create_order(self, cart: CartService) -> dict[str, Any]:
        cart_items = cart.get_items()
        if not cart_items:
            raise ValueError("Cannot create an order from an empty cart.")

        order_items: list[dict[str, Any]] = []
        products_to_update = []
        total = 0

        for cart_item in cart_items:
            product_id: UUID = cart_item.product.id
            product = self._product_repository.get_product_by_id(product_id)
            if product is None:
                raise ValueError(f"Product with ID {product_id} no longer exists.")
            if cart_item.quantity > product.quantity:
                raise ValueError(
                    f"Not enough stock for product with ID {product_id}."
                )
            if (
                isinstance(product.price, bool)
                or not isinstance(product.price, (int, float))
                or product.price < 0
            ):
                raise ValueError(f"Invalid price for product with ID {product_id}.")

            item_total = product.price * cart_item.quantity
            order_items.append(
                {
                    "product_id": product_id,
                    "name": product.name,
                    "price": product.price,
                    "quantity": cart_item.quantity,
                    "total": item_total,
                }
            )
            products_to_update.append((product, cart_item.quantity))
            total += item_total

        payment_status = self._payment_service.process_payment(total)
        if payment_status is not PaymentStatus.SUCCESS:
            raise RuntimeError("Payment failed. The order was not completed.")

        # Reduce stock only after payment succeeds.
        for product, quantity in products_to_update:
            product.quantity -= quantity

        cart.clear()
        return {
            "items": order_items,
            "total": total,
            "status": OrderStatus.CONFIRMED,
        }
