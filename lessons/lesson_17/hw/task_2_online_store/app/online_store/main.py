from uuid import uuid4

from .models.product import Product
from .repositories.product_repository import ProductRepository
from .services.cart_service import CartService
from .services.order_service import OrderService
from .services.payment_service import PaymentService, PaymentStatus


def main() -> None:
    repository = ProductRepository()
    laptop = Product(uuid4(), "Laptop", 1200.00, 5)
    mouse = Product(uuid4(), "Mouse", 25.00, 10)
    repository.add_product(laptop)
    repository.add_product(mouse)

    payment_service = PaymentService()
    cart = CartService(repository)
    order_service = OrderService(repository, payment_service)

    try:
        cart.add_product(laptop.id)
        cart.add_product(mouse.id, 2)
        print(f"Cart total: {cart.calculate_total_price()}")

        order = order_service.create_order(cart)
        print(f"Order status: {order['status'].name}")
        print(f"Laptop stock: {laptop.quantity}")
        print(f"Mouse stock: {mouse.quantity}")
    except (ValueError, RuntimeError) as error:
        print(f"Order error: {error}")

    failed_cart = CartService(repository)
    failed_cart.add_product(mouse.id)
    payment_service.set_payment_status(PaymentStatus.FAILED)
    stock_before_payment = mouse.quantity

    try:
        order_service.create_order(failed_cart)
    except (ValueError, RuntimeError) as error:
        print(f"Payment error: {error}")
        print(f"Mouse stock unchanged: {mouse.quantity == stock_before_payment}")


if __name__ == "__main__":
    main()
