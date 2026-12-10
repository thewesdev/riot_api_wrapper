from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.level import Level

class ChallengePointDto(DtoModel):
    level: Level = Level.NONE
    current: int = 0
    max: int = 0
    percentile: int | float = 0