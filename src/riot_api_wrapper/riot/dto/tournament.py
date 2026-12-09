from riot_api_wrapper.riot.dto.model import DtoModel

class TournamentPhaseDto(DtoModel):
    id: int = 0
    registration_time: int = 0
    start_time: int = 0
    cancelled: bool = False

class TournamentDto(DtoModel):
    id: int = 0
    theme_id: int = 0
    name_key: str = ''
    name_key_secondary: str = ''
    schedule: list[TournamentPhaseDto] = []