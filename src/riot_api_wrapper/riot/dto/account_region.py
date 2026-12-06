from enum import Enum

class AccountRegionDto(str, Enum):
    AMERICAS = "americas"
    EUROPE = "europe"
    ASIA = "asia"
    SEA = "sea"
