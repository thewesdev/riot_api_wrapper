from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.banned_champions import BannedChampionsDto
from riot_api_wrapper.riot.dto.observer import ObserverDto
from riot_api_wrapper.riot.dto.current_game_participants import CurrentGameParticipantDto

class CurrentGameInfoDto(DtoModel):
    game_id: int = 0
    game_type: str = ''
    game_start_time: int = 0
    map_id: int = 0
    game_length: int = 0
    platform_id: str = ''
    game_mode: str = ''
    banned_champions: list[BannedChampionsDto] = []
    game_queue_config_id: int = 0
    observers: ObserverDto = Field(default_factory=ObserverDto)
    participants: list[CurrentGameParticipantDto] = []