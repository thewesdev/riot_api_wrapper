from dataclasses import dataclass, field

from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.enums.division import Division

@dataclass(frozen=True, slots=True)
class LeagueItemDto:
    fresh_blood: bool = False
    wins: int = 0
    mini_series: MiniSeriesDto = field(default_factory=MiniSeriesDto)
    inactive: bool = False
    veteran: bool = False
    hot_streak: bool = False
    rank: Division = Division.IV
    league_points: int = 0
    losses: int = 0
    puuid: str = ''