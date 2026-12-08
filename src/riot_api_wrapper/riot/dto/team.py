from dataclasses import dataclass, field

from riot_api_wrapper.riot.dto.player import PlayerDto

@dataclass(frozen=True, slots=True)
class TeamDto:
    id: str = ''
    tournament_id: int = 0
    name: str = ''
    icon_id: int = 0
    tier: int = 0
    captain: str = ''
    abbreviation: str = ''
    players: list[PlayerDto] = field(default_factory=list)