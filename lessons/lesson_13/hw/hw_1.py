
from decimal import Decimal
from pprint import pprint
from typing import Any
import inspect


class ObjectAnalyzer:
    """Analyzes Python objects and provides information about their structure."""

    def __init__(self, obj: object) -> None:
        """Initialize the analyzer with an object.

        Args:
            obj: The object to analyze.
        """
        self._object: object = obj

    def get_type(self) -> str:
        """Get the name of the object's class.

        Returns:
            The class name as a string.
        """
        return type(self._object).__name__

    def get_attributes(self) -> list[str]:
        """Get all available attribute names of the object.

        Returns:
            A list containing attribute names.
        """
        return list(vars(self._object).keys())

    def get_methods(self) -> list[str]:
        """Get the names and signatures of the object's bound methods.

        Returns:
            A list of method signatures represented as strings.
        """
        members = inspect.getmembers(
            self._object,
            predicate=inspect.ismethod
        )

        result: list[str] = []

        for name, method in members:
            result.append(f"{name}{inspect.signature(method)}")

        return result

    def get_inheritance(self) -> tuple[str, ...]:
        """Get the object's class inheritance hierarchy.

        Returns:
            A tuple containing class names in MRO order.
        """
        return tuple(
            cls.__name__
            for cls in type(self._object).__mro__
        )

    def get_documentation(self) -> str | None:
        """Get the object's documentation string.

        Returns:
            The documentation string, or None if unavailable.
        """
        return self._object.__doc__

    def get_attribute(self, name: str) -> Any:
        """Retrieve an attribute dynamically by name.

        Args:
            name: The name of the attribute to retrieve.

        Returns:
            The attribute value, or None if the attribute doesn't exist.
        """
        return getattr(self._object, name, None)

    def set_attribute(self, name: str, value: Any) -> None:
        """Set or create an attribute dynamically.

        Args:
            name: The name of the attribute to set.
            value: The value to assign to the attribute.
        """
        setattr(self._object, name, value)

    def analyze(self) -> dict[str, Any]:
        """Generate a structured report containing all analysis results.

        Returns:
            A dictionary containing the object's type, attributes,
            methods, inheritance hierarchy, and documentation.
        """
        return {
            "type": self.get_type(),
            "attributes": self.get_attributes(),
            "methods": self.get_methods(),
            "inheritance": self.get_inheritance(),
            "documentation": self.get_documentation(),
        }


def analyze(obj: object) -> dict[str, Any]:
    """Analyze an object and return a structured report.

    Args:
        obj: The object to analyze.

    Returns:
        A dictionary containing the object's analysis results.
    """
    analyzer = ObjectAnalyzer(obj)
    return analyzer.analyze()


# Example
class Animal:
    """Base class representing an animal."""

    def __init__(self, name: str) -> None:
        """Initialize an animal.

        Args:
            name: The animal's name.
        """
        self.name: str = name

    def speak(self) -> str:
        """Return a generic animal sound.

        Returns:
            A string representing the animal's sound.
        """
        return "Some sound"


class Dog(Animal):
    """A dog."""

    def bark(self) -> str:
        """Return a dog's bark.

        Returns:
            The sound 'Woof!'.
        """
        return "Woof!"


dog = Dog("Buddy")

report = analyze(dog)
pprint(report)
