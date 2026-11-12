from enum import Enum


class EventType(Enum):
    DEATH = "death"
    LEVEL_UP = "levelUp"
    EXPIRIENCE_GAIN = "experience_gained"


class GameEventException(Exception):
    def __init__(self, event_type: EventType, details):
        self.event_type = event_type
        self.details = details


def level_up(level: int, experience: int) -> None:
    raise GameEventException(
        event_type=EventType.LEVEL_UP,
        details={
            "new_level": level,
            "experience_gained": experience,
        },
    )


def player_died(cause: str) -> None:
    raise GameEventException(
        event_type=EventType.DEATH,
        details={
            "cause": cause,
            "character": "Mouse",
        },
    )


def handle_game_event(event: GameEventException) -> None:
    match event.event_type:
        case EventType.DEATH:
            print("Character died!")
            print(f"Cause: {event.details['cause']}")
            print(f"Character: {event.details['character']}")

        case EventType.LEVEL_UP:
            print("Character leveled up!")
            print(f"New level: {event.details['new_level']}")
            print(f"Experience gained: {event.details['experience_gained']}")

        case _:
            print(f"Unknown game event: {event.event_type}")


try:
    level_up(5, 100)
except GameEventException as event:
    handle_game_event(event)


try:
    player_died("Deadly bite")
except GameEventException as event:
    handle_game_event(event)
