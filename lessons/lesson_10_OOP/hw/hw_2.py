from numbers import Real

class Product:
    def __init__(
        self,
        name: str,
        price: float,
        quantity: int,
        category: str,
    ):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self) -> str:
        """Property decorator for encapsulating name"""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        """Name setter decorator, check if new name not empty and string
        Args:
            value: new name to assign
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Product name cannot be empty")
        self.__name = value.strip()

    @property
    def price(self) -> float:
        """Encapsulated price with @property decorator"""
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        """Price setter decorator, check if new price is a number and not negative
        Args:
            value: new price to assign
        """
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("Price must be a number")
        if value < 0:
            raise ValueError("Price cannot be negative")
        self.__price = float(value)

    @property
    def quantity(self) -> int:
        """Encapsulated quantity"""
        return self.__quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        """Quantity setter decorator, check if new quantity is a number and not negative
        Args:
            value: new quantity to assign
        """
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Quantity must be an integer")
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self.__quantity = value

    @property
    def category(self) -> str:
        """Encapsulated category property"""
        return self.__category

    @category.setter
    def category(self, value: str) -> None:
        """Category setter decorator, check if new category is a string and not empyt
        Args:
            value: new quantity to assign
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Category cannot be empty")
        self.__category = value.strip()

    def increase_stock(self, amount: int) -> None:
        """Increases product by certain amount
        Args:
            amount: Amount to increase product with
        """
        self._validate_stock_amount(amount)
        self.quantity += amount

    def decrease_stock(self, amount: int) -> None:
        """Decreasing product by certain amount
        Args:
            amount: Amount to decrease product with
        """
        self._validate_stock_amount(amount)
        if amount > self.quantity:
            raise ValueError("Not enough product")
        self.quantity -= amount

    def calculate_total_value(self) -> float:
        """Caclculates total value of the product
        Returns: float"""
        return self.price * self.quantity

    def __str__(self) -> str:
        """Returns a readable string describing the product."""
        return (
            f"{self.name} ({self.category}): "
            f"{self.quantity} in product at {self.price:.2f} each"
        )

    def __repr__(self) -> str:
        """Returns a detailed representation of the product"""
        return (
            f"Product(name={self.name!r}, price={self.price!r}, "
            f"quantity={self.quantity!r}, category={self.category!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Compares products by name, price, and category.

        Args:
            other: The product to compare with.

        Returns:
            True if both products describe the same product, otherwise False.
        """
        if not isinstance(other, Product):
            return NotImplemented
        return (
            self.name == other.name
            and self.price == other.price
            and self.category == other.category
        )

    def __lt__(self, other: object) -> bool:
        """Checks whether this product's price is lower than another's.

        Args:
            other: The product to compare with.

        Returns:
            True if this product is cheaper, otherwise False.
        """
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other: object) -> "Product":
        """Creates a new product with the combined quantity.

        Args:
            other: A matching product whose quantity will be added.

        Returns:
            A new Product; neither input product is changed.

        Raises:
            ValueError: If the products have different names, prices, or categories.
        """
        if not isinstance(other, Product):
            return NotImplemented
        if self != other:
            raise ValueError("Can only combine matching products")

        return Product(
            self.name,
            self.price,
            self.quantity + other.quantity,
            self.category,
        )

    def __mul__(self, scale: int) -> "Product":
        """Creates a new product with quantity multiplied by a scale.

        Args:
            scale: A non-negative integer multiplier.

        Returns:
            A new Product; this product is not changed.

        Raises:
            TypeError: If scale is not an integer.
            ValueError: If scale is negative.
        """
        if isinstance(scale, bool) or not isinstance(scale, int):
            raise TypeError("Quantity multiplier must be an integer")
        if scale < 0:
            raise ValueError("Quantity multiplier cannot be negative")

        return Product(
            self.name,
            self.price,
            self.quantity * scale,
            self.category,
        )

    def __rmul__(self, factor: int) -> "Product":
        """Supports multiplying a product by an integer on the left.

        Args:
            factor: A non-negative integer multiplier.

        Returns:
            A new Product with the multiplied quantity.
        """
        return self * factor

    def _validate_stock_amount(self, amount: int) -> None:
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("Stock amount must be an integer")
        if amount <= 0:
            raise ValueError("Stock amount must be positive")


# Приклад використання
product1 = Product("Keyboard", 1500, 10, "Electronics")
product2 = Product("Keyboard", 1500, 5, "Electronics")

print(product1 == product2) # True: та сама назва, ціна й категорія
print(product1 < Product("Mouse", 800, 4, "Electronics")) # False
combined = product1 + product2
tripled = product1 * 3

print(combined.quantity) # 15
print(tripled.quantity) # 30
print(product1.quantity) # 10
print(product1.calculate_total_value()) # 15000.0
