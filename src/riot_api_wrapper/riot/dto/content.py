from riot_api_wrapper.riot.dto.model import DtoModel

class ContentDto(DtoModel):
    locale: str = ''
    content: str = ''