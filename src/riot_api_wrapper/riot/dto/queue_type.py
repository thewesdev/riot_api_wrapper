from enum import Enum

class QueueType(str, Enum):
    RANKED_SOLO_5X5 = "RANKED_SOLO_5x5"
    RANKED_TFT = "RANKED_TFT"
    RANKED_FLEX_SR = "RANKED_FLEX_SR"
    RANKED_FLEX_TT = "RANKED_FLEX_TT"