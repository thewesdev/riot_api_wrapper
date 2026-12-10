from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.challenge.info import ChallengeInfoDto
from riot_api_wrapper.riot.dto.player.client_preferences import PlayerClientPreferencesDto
from riot_api_wrapper.riot.dto.challenge.point import ChallengePointDto

class PlayerInfoDto(DtoModel):
    challenges: list[ChallengeInfoDto] = []
    preferences: PlayerClientPreferencesDto = Field(default_factory=PlayerClientPreferencesDto)
    total_points: ChallengePointDto = Field(default_factory=ChallengePointDto)
    category_points: dict[str, ChallengePointDto] = Field(default_factory=dict)