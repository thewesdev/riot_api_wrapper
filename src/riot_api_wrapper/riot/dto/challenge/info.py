from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.level import Level

class ChallengeInfoDto(DtoModel):
    percentile: float = 0.0
    players_in_level: int = 0
    achieved_time: int = 0
    value: float = 0.0
    challenge_id: int = 0
    level: Level = Level.NONE
    position: int = 0