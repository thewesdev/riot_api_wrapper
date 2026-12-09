from riot_api_wrapper.riot.dto.match.participant import ParticipantDto
from riot_api_wrapper.riot.dto.match.team import TeamDto
from riot_api_wrapper.riot.dto.model import DtoModel

class InfoDto(DtoModel):
    end_of_game_result: str = ''
    game_creation: int = 0
    game_duration: int = 0
    game_end_timestamp: int = 0
    game_id: int = 0
    game_mode: str = ''
    game_name: str = ''
    game_start_timestamp: int = 0
    game_type: str = ''
    game_version: str = ''
    map_id: int = 0
    participants: list[ParticipantDto] = []
    platform_id: str = ''
    queue_id: int = 0
    teams: list[TeamDto] = []
    tournament_code: str = ''