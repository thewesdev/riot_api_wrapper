from riot_api_wrapper.riot.dto.model import DtoModel

class UpdateDto(DtoModel):
    id: int = 0
    author: str = ''
    publish: bool = False
    publish_locations: list[str] = []
    created_at: str = ''
    updated_at: str = ''