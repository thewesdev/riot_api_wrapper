from enum import Enum

class Position(str, Enum):
    UNSELECTED = "UNSELECTED"
    FILL = "FILL"
    TOP = "TOP"
    JUNGLE = "JUNGLE"
    MID = "MID"
    BOTTOM = "BOTTOM"
    UTILITY = "UTILITY"