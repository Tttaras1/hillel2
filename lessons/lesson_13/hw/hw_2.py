class PluginMeta(type):
    """Metaclass responsible for plugin validation and registration."""

    __registry: dict[str, type] = {}

    def __new__(
        mcs,
        name: str,
        bases: tuple[type, ...],
        namespace: dict[str, object],
    ) -> type:
        """Validate and register plugin classes."""

        cls = super().__new__(mcs, name, bases, namespace)

        if name != "Plugin":
            if "execute" not in namespace:
                raise TypeError(f"Plugin '{name}' must implement execute()")

            if not callable(namespace["execute"]):
                raise TypeError(f"Plugin '{name}': execute must be callable")

            mcs.__registry[name] = cls

        return cls

    @classmethod
    def get_plugin(mcs, name: str) -> type | None:
        """Return a registered plugin class by name."""
        return mcs.__registry.get(name)


class Plugin(metaclass=PluginMeta):
    """Base class for all plugins."""

    name: str = "Base Plugin"


class EmailPlugin(Plugin):
    """Plugin responsible for email operations."""

    name: str = "Email Plugin"

    def execute(self) -> None:
        """Execute email plugin functionality."""
        pass


class SlackPlugin(Plugin):
    """Plugin responsible for Slack operations."""

    name: str = "Slack Plugin"

    def execute(self) -> None:
        """Execute Slack plugin functionality."""
        pass


class PluginManager:
    """Find and execute registered plugins."""

    def execute_plugin(self, name: str) -> None:
        """Find and execute a plugin by its class name.

        Args:
            name: Registered plugin class name.

        Raises:
            LookupError: If the requested plugin doesn't exist.
        """
        plugin_class = PluginMeta.get_plugin(name)

        if plugin_class is None:
            raise LookupError(f"Plugin '{name}' not found")

        plugin = plugin_class()
        plugin.execute()
