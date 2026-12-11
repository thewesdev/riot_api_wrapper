from riot_api_wrapper.riot.dto.content import ContentDto
from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.dto.update import UpdateDto
from riot_api_wrapper.riot.enums.incident_severity import IncidentSeverity
from riot_api_wrapper.riot.enums.maintenance_status import MaintenanceStatus

class StatusDto(DtoModel):
    id: int = 0
    maintenance_status: MaintenanceStatus | None = None
    incident_severity: IncidentSeverity | None = None
    titles: list[ContentDto] = []
    updates: list[UpdateDto] = []
    created_at: str = ''
    archive_at: str | None = None
    updated_at: str | None = None
    platforms: list[str] = []