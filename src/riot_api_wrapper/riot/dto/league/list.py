from riot_api_wrapper.riot.dto.league.item import LeagueItemDto
from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier

class LeagueListDto(DtoModel):
    league_id: str = ''
    entries: list[LeagueItemDto] = []
    tier: Tier = Tier.IRON
    name: str = ''
    queue: QueueType = QueueType.RANKED_SOLO_5X5