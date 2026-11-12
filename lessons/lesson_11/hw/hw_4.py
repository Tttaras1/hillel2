
from abc import ABC, abstractmethod


class InsufficientResourcesException(Exception):
    def __init__(
        self,
        required_resource: str,
        required_amount: int,
        current_amount: int,
    ) -> None:
        self.required_resource = required_resource
        self.required_amount = required_amount
        self.current_amount = current_amount

        super().__init__(
            f"Not enough {required_resource}. "
            f"Required: {required_amount}, available: {current_amount}"
        )


class GameAction(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def drain_resources(self, player: Player) -> None:
        pass


class JumpAction(GameAction):
    def __init__(self):
        super().__init__("Jump")

    def drain_resources(self, player: Player) -> None:
        required_stamina = 10
        current_stamina = player.resources["stamina"]

        if current_stamina < required_stamina:
            raise InsufficientResourcesException(
                required_resource="stamina",
                required_amount=required_stamina,
                current_amount=current_stamina,
            )

        player.resources["stamina"] -= required_stamina


class Player:
    def __init__(
        self,
        gold: int,
        stamina: int,
        health: int,
        experience: int,
    ):
        self.resources = {
            "gold": gold,
            "stamina": stamina,
            "health": health,
            "experience": experience,
        }

    def perform_action(self, action: GameAction) -> None:
        try:
            action.drain_resources(self)
            print(f"{action.name} completed successfully!")

        except InsufficientResourcesException as error:
            print(f"Cannot perform {action.name}!")
            print(error)


rogue = Player(10, 50, 100, 0)
barbarian = Player(10, 5, 200, 0)

jump = JumpAction()

rogue.perform_action(jump)
barbarian.perform_action(jump)
