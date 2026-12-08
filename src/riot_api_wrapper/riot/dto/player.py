from dataclasses import dataclass
from enum import Enum

class Position(str, Enum):
    UNSELECTED = "UNSELECTED"
    FILL = "FILL"
    TOP = "TOP"
    JUNGLE = "JUNGLE"
    MID = "MID"
    BOTTOM = "BOTTOM"
    UTILITY = "UTILITY"

class Role(str, Enum):
    CAPTAIN = "CAPTAIN"
    MEMBER = "MEMBER"

@dataclass(frozen = True, slots = True)
class PlayerDto:
    puuid: str = ''
    team_id: str = ''
    position: Position = Position.UNSELECTED
    role: Role = Role.MEMBER