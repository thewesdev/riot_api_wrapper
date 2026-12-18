from riot_api_wrapper.riot.dto.model import DtoModel

class SummonerDto(DtoModel):
    profile_icon_id: int = 0
    revision_data: int = 0
    puuid: str = ''
    summoner_level: int = 0
