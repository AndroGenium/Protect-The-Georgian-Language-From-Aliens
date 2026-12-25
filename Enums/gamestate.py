from enum import Enum, auto

class GameState(Enum):
    STARTING_MENU = auto()
    PLAYING = auto()
    RETRY_MENU = auto()