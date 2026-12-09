from riot_api_wrapper.riot.dto.model import DtoModel

class ChampionInfoDto(DtoModel):
    new_player: list[int] = []
    sr: list[int] = []