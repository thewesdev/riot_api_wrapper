from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.player.player import PlayerDto

class TeamDto(DtoModel):
    id: str = ''
    tournament_id: int = 0
    name: str = ''
    icon_id: int = 0
    tier: int = 0
    captain: str = ''
    abbreviation: str = ''
    players: list[PlayerDto] = []