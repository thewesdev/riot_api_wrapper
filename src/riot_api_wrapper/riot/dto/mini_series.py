from riot_api_wrapper.riot.dto.model import DtoModel

class MiniSeriesDto(DtoModel):
    losses: int = 0
    progress: str = ''
    target: int = 0
    wins: int = 0