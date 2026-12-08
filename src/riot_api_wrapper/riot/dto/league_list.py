from dataclasses import dataclass, field

from riot_api_wrapper.riot.dto.league_item import LeagueItemDto
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier

@dataclass(frozen=True, slots=True)
class LeagueListDto:
    league_id: str = ''
    entries: list[LeagueItemDto] = field(default_factory=list)
    tier: Tier = Tier.IRON
    name: str = ''
    queue: QueueType = QueueType.RANKED_SOLO_5X5