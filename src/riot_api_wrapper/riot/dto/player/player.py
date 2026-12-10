from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.position import Position
from riot_api_wrapper.riot.enums.role import Role

class PlayerDto(DtoModel):
    puuid: str = ''
    team_id: str = ''
    position: Position = Position.UNSELECTED
    role: Role = Role.MEMBER