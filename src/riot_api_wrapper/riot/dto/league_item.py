from pydantic import Field

from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.division import Division

class LeagueItemDto(DtoModel):
    fresh_blood: bool = False
    wins: int = 0
    mini_series: MiniSeriesDto = Field(default_factory=MiniSeriesDto)
    inactive: bool = False
    veteran: bool = False
    hot_streak: bool = False
    rank: Division = Division.IV
    league_points: int = 0
    losses: int = 0
    puuid: str = ''