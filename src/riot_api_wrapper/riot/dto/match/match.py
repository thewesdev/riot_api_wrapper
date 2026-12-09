from pydantic import Field

from riot_api_wrapper.riot.dto.match.info import InfoDto
from riot_api_wrapper.riot.dto.match.metadata import MetadataDto
from riot_api_wrapper.riot.dto.model import DtoModel

class MatchDto(DtoModel):
    metadata: MetadataDto = Field(default_factory=MetadataDto)
    info: InfoDto = Field(default_factory=InfoDto)