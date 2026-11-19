class SingletonLogger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def log(self, message: str) -> None:
        print(f"[LOG] {message}")


class Application:
    def run(self) -> None:
        logger = SingletonLogger()
        logger.log("Application started")

    def stop(self) -> None:
        logger = SingletonLogger()
        logger.log("Application stopped")


app = Application()
app.run()
app.stop()

another_logger = SingletonLogger()
print(SingletonLogger() is another_logger)  # True


print("Version with DI")

from abc import ABC, abstractmethod


class Logger(ABC):
    @abstractmethod
    def log(self, message: str) -> None:
        pass


class ConsoleLogger(Logger):
    def log(self, message: str) -> None:
        print(f"[CONSOLE] {message}")


class FileLogger(Logger):
    def log(self, message: str) -> None:
        print(f"[FILE] {message}")


class Application2:
    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def run(self) -> None:
        self.logger.log("Application started")

    def stop(self) -> None:
        self.logger.log("Application stopped")


console_logger = ConsoleLogger()
app = Application2(console_logger)

app.run()
app.stop()

file_logger = FileLogger()
another_app = Application2(file_logger)

another_app.run()
another_app.stop()

# Personally I prefer DI since it's a basic approach in injecting dependency in Angular
# and I worked with it a lot. I would say it is easier to implement DI and just live with it
# then later refactore the whole codebase because something became obsolette

# In terms of testing I don't see any issues with testing both approaches.
# With simpleunit tests we could cover all cases and test each module independently.
# Yes, integration tests could be a bottlneck in DI approach if we don't provide logger module
# But it is always possible to stub it

