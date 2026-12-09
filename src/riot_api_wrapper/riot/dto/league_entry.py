from pydantic import Field

from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier

class LeagueEntryDto(DtoModel):
    league_id: str = ''
    summoner_id: str = ''
    puuid: str = ''
    queue_type: QueueType = QueueType.RANKED_SOLO_5X5
    tier: Tier = Tier.IRON
    rank: str = ''
    league_points: int = 0
    wins: int = 0
    losses: int = 0
    hot_streak: bool = False
    veteran: bool = False
    fresh_blood: bool = False
    inactive: bool = False
    mini_series: MiniSeriesDto = Field(default_factory=MiniSeriesDto)