from unittest.mock import Mock
from uuid import uuid4

import pytest

from ..app.online_store.main import main
from ..app.online_store.models.order_status import OrderStatus
from ..app.online_store.models.product import Product
from ..app.online_store.repositories.product_repository import (
    ProductRepository,
)
from ..app.online_store.services.cart_service import CartService
from ..app.online_store.services.order_service import OrderService
from ..app.online_store.services.payment_service import (
    PaymentService,
    PaymentStatus,
)


@pytest.fixture
def products() -> tuple[Product, Product]:
    return (
        Product(uuid4(), "Laptop", 1200.00, 5),
        Product(uuid4(), "Mouse", 25.00, 10),
    )


@pytest.fixture
def product_repository(products: tuple[Product, Product]) -> ProductRepository:
    repository = ProductRepository()
    for product in products:
        repository.add_product(product)
    return repository


@pytest.fixture
def cart(product_repository: ProductRepository) -> CartService:
    return CartService(product_repository)


@pytest.fixture
def payment_mock() -> Mock:
    payment = Mock(spec=PaymentService)
    payment.process_payment.return_value = PaymentStatus.SUCCESS
    return payment


@pytest.fixture
def order_service(
    product_repository: ProductRepository, payment_mock: Mock
) -> OrderService:
    return OrderService(product_repository, payment_mock)


# ProductRepository unit tests

def test_repository_adds_product(products: tuple[Product, Product]) -> None:
    repository = ProductRepository()

    repository.add_product(products[0])

    assert repository.get_product_by_id(products[0].id) is products[0]


def test_repository_rejects_duplicate_id(products: tuple[Product, Product]) -> None:
    repository = ProductRepository()
    repository.add_product(products[0])

    with pytest.raises(ValueError, match="already exists"):
        repository.add_product(products[0])


def test_repository_returns_none_for_unknown_id() -> None:
    repository = ProductRepository()

    assert repository.get_product_by_id(uuid4()) is None


def test_repository_returns_all_products(
    product_repository: ProductRepository, products: tuple[Product, Product]
) -> None:
    assert product_repository.get_all_products() == list(products)


def test_repository_deletes_existing_product(
    product_repository: ProductRepository, products: tuple[Product, Product]
) -> None:
    assert product_repository.delete_product(products[0].id) is True
    assert product_repository.get_product_by_id(products[0].id) is None


def test_repository_returns_false_when_product_does_not_exist() -> None:
    assert ProductRepository().delete_product(uuid4()) is False


# CartService unit tests

def test_cart_adds_one_product_by_default(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id)

    assert cart.get_items()[0].quantity == 1


def test_cart_adds_requested_quantity(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id, 3)

    assert cart.get_items()[0].quantity == 3


def test_cart_adds_quantity_to_existing_item(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id, 2)
    cart.add_product(products[0].id, 2)

    assert cart.get_items()[0].quantity == 4


def test_cart_rejects_product_missing_from_catalog(cart: CartService) -> None:
    with pytest.raises(ValueError, match="does not exist"):
        cart.add_product(uuid4())


def test_cart_rejects_quantity_above_stock(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    with pytest.raises(ValueError, match="available stock"):
        cart.add_product(products[0].id, products[0].quantity + 1)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True])
def test_cart_rejects_invalid_add_quantity(
    cart: CartService, products: tuple[Product, Product], quantity: object
) -> None:
    with pytest.raises((TypeError, ValueError)):
        cart.add_product(products[0].id, quantity)  # type: ignore[arg-type]


def test_cart_removes_existing_product(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id)

    assert cart.remove_product(products[0].id) is True
    assert cart.get_items() == []


def test_cart_returns_false_when_removing_missing_product(cart: CartService) -> None:
    assert cart.remove_product(uuid4()) is False


def test_cart_changes_quantity(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id)

    cart.change_quantity(products[0].id, 3)

    assert cart.get_items()[0].quantity == 3


def test_cart_rejects_change_for_product_not_in_cart(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    with pytest.raises(KeyError, match="not in the cart"):
        cart.change_quantity(products[0].id, 2)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True])
def test_cart_rejects_invalid_changed_quantity(
    cart: CartService, products: tuple[Product, Product], quantity: object
) -> None:
    cart.add_product(products[0].id)

    with pytest.raises((TypeError, ValueError)):
        cart.change_quantity(products[0].id, quantity)  # type: ignore[arg-type]


def test_cart_rejects_changed_quantity_above_stock(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id)

    with pytest.raises(ValueError, match="available stock"):
        cart.change_quantity(products[0].id, products[0].quantity + 1)


def test_empty_cart_total_is_zero(cart: CartService) -> None:
    assert cart.calculate_total_price() == 0


def test_cart_calculates_total_for_multiple_products(
    cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id, 2)
    cart.add_product(products[1].id, 3)

    assert cart.calculate_total_price() == 2475.0


# PaymentService unit tests

@pytest.mark.parametrize(
    "status", [PaymentStatus.SUCCESS, PaymentStatus.FAILED]
)
def test_payment_service_returns_configured_status(status: PaymentStatus) -> None:
    payment = PaymentService()
    payment.set_payment_status(status)

    assert payment.process_payment(50.0) is status


# OrderService unit tests

def test_order_rejects_empty_cart(
    order_service: OrderService, cart: CartService, payment_mock: Mock
) -> None:
    with pytest.raises(ValueError, match="empty cart"):
        order_service.create_order(cart)

    payment_mock.process_payment.assert_not_called()


def test_order_calculates_total_and_reduces_stock_after_success(
    order_service: OrderService,
    cart: CartService,
    products: tuple[Product, Product],
    payment_mock: Mock,
) -> None:
    cart.add_product(products[0].id, 2)
    cart.add_product(products[1].id, 3)

    order = order_service.create_order(cart)

    assert order["total"] == 2475.0
    assert order["status"] is OrderStatus.CONFIRMED
    assert products[0].quantity == 3
    assert products[1].quantity == 7
    assert cart.get_items() == []
    payment_mock.process_payment.assert_called_once_with(2475.0)


def test_payment_failure_does_not_reduce_stock_or_clear_cart(
    order_service: OrderService,
    cart: CartService,
    products: tuple[Product, Product],
    payment_mock: Mock,
) -> None:
    payment_mock.process_payment.return_value = PaymentStatus.FAILED
    cart.add_product(products[0].id, 2)

    with pytest.raises(RuntimeError, match="Payment failed"):
        order_service.create_order(cart)

    assert products[0].quantity == 5
    assert cart.get_items()[0].quantity == 2


@pytest.mark.parametrize("price", [-1, "invalid"])
def test_order_rejects_invalid_price_before_payment(
    order_service: OrderService,
    cart: CartService,
    products: tuple[Product, Product],
    payment_mock: Mock,
    price: object,
) -> None:
    cart.add_product(products[0].id)
    products[0].price = price

    with pytest.raises(ValueError, match="Invalid price"):
        order_service.create_order(cart)

    payment_mock.process_payment.assert_not_called()


def test_order_rejects_stock_change_before_payment(
    order_service: OrderService,
    cart: CartService,
    products: tuple[Product, Product],
    payment_mock: Mock,
) -> None:
    cart.add_product(products[0].id, 2)
    products[0].quantity = 1

    with pytest.raises(ValueError, match="Not enough stock"):
        order_service.create_order(cart)

    payment_mock.process_payment.assert_not_called()


def test_order_rejects_product_removed_from_catalog(
    order_service: OrderService,
    cart: CartService,
    product_repository: ProductRepository,
    products: tuple[Product, Product],
    payment_mock: Mock,
) -> None:
    cart.add_product(products[0].id)
    product_repository.delete_product(products[0].id)

    with pytest.raises(ValueError, match="no longer exists"):
        order_service.create_order(cart)

    payment_mock.process_payment.assert_not_called()


def test_same_cart_cannot_be_ordered_twice(
    order_service: OrderService, cart: CartService, products: tuple[Product, Product]
) -> None:
    cart.add_product(products[0].id)
    order_service.create_order(cart)

    with pytest.raises(ValueError, match="empty cart"):
        order_service.create_order(cart)


# Integration test across repository, cart, order, and payment services

def test_full_store_checkout_flow(
    product_repository: ProductRepository, products: tuple[Product, Product]
) -> None:
    payment = PaymentService()
    cart = CartService(product_repository)
    order_service = OrderService(product_repository, payment)

    cart.add_product(products[0].id)
    cart.add_product(products[1].id, 2)
    order = order_service.create_order(cart)

    assert order["total"] == 1250.0
    assert order["status"] is OrderStatus.CONFIRMED
    assert product_repository.get_product_by_id(products[0].id).quantity == 4
    assert product_repository.get_product_by_id(products[1].id).quantity == 8
    assert cart.get_items() == []


def test_main_example_handles_payment_error(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    output = capsys.readouterr().out
    assert "Order status: CONFIRMED" in output
    assert "Payment error: Payment failed" in output
    assert "Mouse stock unchanged: True" in output
