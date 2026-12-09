from riot_api_wrapper.riot.dto.model import DtoModel

class BanDto(DtoModel):
    champion_id: int = 0
    pick_turn: int = 0