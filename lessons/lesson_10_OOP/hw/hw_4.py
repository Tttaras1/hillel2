import copy


class Document:
    def __init__(self, title, author, content, sections, metadata):
        self.title = title
        self.author = author
        self.content = content
        self.sections = sections
        self.metadata = metadata

    def clone(self):
        return copy.deepcopy(self)


class TemplateRegistry():
    
    def __init__(self) -> None:
        self.__registry__: dict[str, Document] = {}

    def register(self, name: str, prototype: Document) -> None:
        if not isinstance(prototype, Document):
            raise TypeError("Template must be a Document")

        self.__registry__[name] = prototype

    def unregister(self, name: str) -> None:
        del self.__registry__[name]

    def get_template(self, name: str) -> Document | None:
        return self.__registry__[name]
    
    def clone(self, name: str) -> Document | None:
        registered_document = self.__registry__.get(name)
        
        if registered_document is None:
            raise KeyError(f"Template {name} is not found!")

        if not isinstance(registered_document, Document):
            raise TypeError("Template must be a Document!")
        
        return registered_document.clone()
    
    def items(self) -> list[tuple[str, Document]]:
        """Returns the registered templates as (name, document) pairs."""
        return list(self.__registry__.items())
    
    



registry = TemplateRegistry()

# Створюємо та реєструємо шаблони
registry.register(
    "technical_report",
    Document(
        "Технічний звіт",
        "Команда розробки",
        "Опис виконаної технічної роботи",
        ["Вступ", "Результати"],
        {"details": {"tags": ["технічний"], "version": 1}},
    ),
)

registry.register(
    "learning_document",
    Document(
        "Навчальний документ",
        "Викладач",
        "Навчальні матеріали",
        ["Тема", "Приклади"],
        {"details": {"tags": ["навчальний"], "version": 1}},
    ),
)

registry.register(
    "commercial_offer",
    Document(
        "Комерційна пропозиція",
        "Відділ продажів",
        "Пропозиція для клієнта",
        ["Послуги", "Вартість"],
        {"details": {"tags": ["комерційний"], "version": 1}},
    ),
)

# Створюємо по дві копії кожного шаблону та змінюємо першу
for template_name, doc in registry.items():
    original = registry.get_template(template_name)
    first_copy = registry.clone(template_name)
    second_copy = registry.clone(template_name)

    first_copy.title += " — змінена копія"
    first_copy.sections.append("Новий розділ")
    first_copy.metadata["details"]["tags"].append("змінено")

    print(f"Шаблон: {template_name}")
    print("Прототип:", original.title, original.sections, original.metadata)
    print("Перша копія:", first_copy.title, first_copy.sections, first_copy.metadata)
    print("Друга копія:", second_copy.title, second_copy.sections, second_copy.metadata)