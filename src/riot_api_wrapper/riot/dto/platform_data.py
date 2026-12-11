from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.status import StatusDto

class PlatformDataDto(DtoModel):
    id: str = ''
    name: str = ''
    locales: list[str] = []
    maintenances: list[StatusDto] = []
    incidents: list[StatusDto] = []