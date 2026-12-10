from enum import Enum

class State(str, Enum):
    DISABLED = "DISABLED"
    ENABLED = "ENABLED"
    HIDDEN = "HIDDEN"
    ARCHIVED = "ARCHIVED"