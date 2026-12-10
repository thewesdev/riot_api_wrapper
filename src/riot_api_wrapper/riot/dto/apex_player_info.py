from riot_api_wrapper.riot.dto.model import DtoModel

class ApexPlayerInfoDto(DtoModel):
    puuid: str = ''
    value: float = 0.0
    position: int = 0