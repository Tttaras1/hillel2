import datetime


class Meta(type):

    def __new__(
        mcs,
        name: str,
        bases: tuple[type, ...],
        namespace: dict[str, object],
    ) -> type:
        """Validate and register plugin classes."""

        if "version" not in namespace:
            raise TypeError(f"Class should have version attribute!")

        if "execute" not in namespace:
            raise TypeError(f"Class '{name}' must implement execute()")

        if name == "":
            raise NameError(f"Error shouldn't be empty")

        cls = super().__new__(mcs, name, bases, namespace)
        setattr(cls, "created_at", datetime.datetime.now())

        return cls
