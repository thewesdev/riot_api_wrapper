from pydantic import Field

from riot_api_wrapper.riot.dto.match.ban import BanDto
from riot_api_wrapper.riot.dto.match.objectives import ObjectivesDto
from riot_api_wrapper.riot.dto.model import DtoModel

class TeamDto(DtoModel):
    bans: list[BanDto] = []
    objectives: ObjectivesDto = Field(default_factory=ObjectivesDto)
    team_id: int = 0
    win: bool = False