from enum import Enum

class ApiType(str, Enum):
    PERSONAL = "personal"
    PROD = "prod"