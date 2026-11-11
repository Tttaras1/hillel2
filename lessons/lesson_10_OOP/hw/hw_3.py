import math
from typing import Any

# Завдання 3. Дескриптори для валідації даних


class ValidatedAttribute:

    def __init__(
        self,
        expected_type: type | tuple[type, ...],
        min_value: int | float | None = None,
        max_value: int | float | None = None,
        allow_empty: bool = False,
    ) -> None:
        self.expected_type = expected_type
        self.min_value = min_value
        self.max_value = max_value
        self.allow_empty = allow_empty
        self.storage_name: str = ""

    def __set_name__(self, owner: type, name: str):
        self.name = name
        self.storage_name = f"_{name}"
        print(f"Created descriptor for {name} in {owner.__name__}")

    def __get__(self, instance: object | None, owner: type):
        # This line returns descriptor if it was called within class,
        # Otherwise it returns
        if instance is None:
            return self

        return getattr(instance, self.storage_name)

    def __set__(self, instance: object, value: Any) -> None:
        """Validates and stores a value on an instance."""

        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"Price must be a {self.expected_type} for {self.storage_name}"
            )

        if isinstance(value, str) and value == "":
            if self.allow_empty:
                setattr(instance, self.storage_name, value)
                return
            raise ValueError(f"Value shouldn't be empty for {self.storage_name}")

        if self.min_value is not None and value < self.min_value:
            raise ValueError(f"Value must be at least {self.min_value}")

        if self.max_value is not None and value > self.max_value:
            raise ValueError(f"Value must be at most {self.max_value}")

        setattr(instance, self.storage_name, value)


class Employee:
    name = ValidatedAttribute(expected_type=str, allow_empty=False)
    age = ValidatedAttribute(expected_type=int, min_value=18, max_value=100)
    salary = ValidatedAttribute(expected_type=float, min_value=0)


# 3.3. Перевірити роботу
# Створити декілька об'єктів Employee та перевірити:

# Коректне присвоєння значень.
# Спробу передати неправильний тип.
# Спробу передати значення за межами діапазону.
# Спробу присвоїти порожній рядок.
# Незалежність значень атрибутів різних екземплярів.
# Додаткова вимога: передбачити коректну обробку bool, який у Python є підкласом int.

employee1 = Employee()
employee1.name = "Anna"
employee1.age = 30
employee1.salary = 50000.0

employee2 = Employee()
employee2.name = "Oleh"
employee2.age = 25
employee2.salary = 42000.0

print(employee1.name, employee1.age, employee1.salary)
print(employee2.name, employee2.age, employee2.salary)

employee1.name = "Maria"
print(employee1.name)  # Maria
print(employee2.name)  # Oleh


def show_error(description: str, operation) -> None:
    try:
        operation()
    except (TypeError, ValueError) as error:
        print(f"{description}: {error}")


show_error("Неправильний тип", lambda: setattr(employee1, "age", "30"))
show_error("bool замість віку", lambda: setattr(employee1, "age", True))
show_error("Вік нижче мінімуму", lambda: setattr(employee1, "age", 17))
show_error("Вік вище максимуму", lambda: setattr(employee1, "age", 101))
show_error("Порожнє ім'я", lambda: setattr(employee1, "name", ""))
