from enum import Enum

class ApiTypeDto(str, Enum):
    PERSONAL = "personal"
    PROD = "prod"