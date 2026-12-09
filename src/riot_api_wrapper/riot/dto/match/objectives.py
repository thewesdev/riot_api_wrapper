from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel

class ObjectiveDto(DtoModel):
    first: bool = False
    kills: int = 0

class ObjectivesDto(DtoModel):
    baron: ObjectiveDto = Field(default_factory=ObjectiveDto)
    champion: ObjectiveDto = Field(default_factory=ObjectiveDto)
    dragon: ObjectiveDto = Field(default_factory=ObjectiveDto)
    horde: ObjectiveDto = Field(default_factory=ObjectiveDto)
    inhibitor: ObjectiveDto = Field(default_factory=ObjectiveDto)
    riftHerald: ObjectiveDto = Field(default_factory=ObjectiveDto)
    tower: ObjectiveDto = Field(default_factory=ObjectiveDto)