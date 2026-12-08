from dataclasses import dataclass
from enum import Enum

from riot_api_wrapper.riot.enums.position import Position
from riot_api_wrapper.riot.enums.role import Role

@dataclass(frozen = True, slots = True)
class PlayerDto:
    puuid: str = ''
    team_id: str = ''
    position: Position = Position.UNSELECTED
    role: Role = Role.MEMBER