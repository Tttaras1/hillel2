
from __future__ import annotations

from abc import ABC, abstractmethod


class InsufficientResourcesException(Exception):
    """Raised when an action needs more resources than a player has."""

    def __init__(
        self,
        required_resource: str,
        required_amount: int,
        current_amount: int,
    ) -> None:
        """Store the resource and amount information."""
        self.required_resource = required_resource
        self.required_amount = required_amount
        self.current_amount = current_amount

        super().__init__(
            f"Not enough {required_resource}. "
            f"Required: {required_amount}, available: {current_amount}"
        )


class GameAction(ABC):
    """Base class for actions that use player resources."""

    def __init__(self, name: str) -> None:
        """Create an action with a display name."""
        self.name = name

    @abstractmethod
    def drain_resources(self, player: Player) -> None:
        """Use the resources needed to perform the action."""
        raise NotImplementedError


class JumpAction(GameAction):
    """An action that consumes stamina."""

    def __init__(self) -> None:
        """Create a jump action."""
        super().__init__("Jump")

    def drain_resources(self, player: Player) -> None:
        """Consume stamina or raise an error if there is not enough."""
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
    """Store player resources and perform game actions."""

    def __init__(
        self,
        gold: int,
        stamina: int,
        health: int,
        experience: int,
    ) -> None:
        """Create a player with the given resource amounts."""
        self.resources: dict[str, int] = {
            "gold": gold,
            "stamina": stamina,
            "health": health,
            "experience": experience,
        }

    def perform_action(self, action: GameAction) -> None:
        """Perform an action and print its result."""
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
