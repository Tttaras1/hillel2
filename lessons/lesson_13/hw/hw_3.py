import json
from typing import Any


class ConfigManager:
    """Singleton configuration manager."""

    _instance: ConfigManager | None = None
    _initialized: bool = False

    def __new__(cls) -> ConfigManager:
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self) -> None:
        """Initialize configuration only once."""

        if self._initialized:
            return

        default_config = """
        {
            "theme": "light",
            "language": "uk",
            "country": "UA"
        }
        """

        self._settings: dict[str, Any] = json.loads(default_config)
        self._initialized = True

    def __getattr__(self, name: str) -> Any:
        """Retrieve configuration values through attributes."""

        try:
            return self._settings[name]
        except KeyError:
            raise AttributeError(
                f"Configuration has no setting '{name}'"
            ) from None

    def __setattr__(self, name: str, value: Any) -> None:
        """Update configuration through attribute assignment."""

        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            self._settings[name] = value

    def load(self, json_data: str) -> None:
        """Load configuration from a JSON string."""

        settings = json.loads(json_data)

        if not isinstance(settings, dict):
            raise ValueError("Configuration must be a JSON object")

        self._settings = settings

    def save(self) -> str:
        """Serialize current configuration into a JSON string."""

        return json.dumps(
            self._settings,
            indent=4,
            ensure_ascii=False
        )


config = ConfigManager()

print(config.theme)
print(config.language)
print(config.country)

config.theme = "dark"
config.language = "en"
config.country = "IE"

saved_json = config.save()
print(saved_json)

config.load(saved_json)
print(config.theme)
print(config.language)
print(config.country)

another_config = ConfigManager()
print(config is another_config)  # True