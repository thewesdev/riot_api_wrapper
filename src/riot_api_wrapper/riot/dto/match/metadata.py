from riot_api_wrapper.riot.dto.model import DtoModel

class MetadataDto(DtoModel):
    data_version: str = ''
    match_id: str = ''
    participants: list[str] = []