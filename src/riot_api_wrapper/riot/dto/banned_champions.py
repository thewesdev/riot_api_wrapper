from riot_api_wrapper.riot.dto.model import DtoModel

class BannedChampionsDto(DtoModel):
    pick_turn: int = 0
    champion_id: int = 0
    team_id: int = 0