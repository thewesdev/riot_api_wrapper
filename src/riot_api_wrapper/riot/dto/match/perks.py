from pydantic import Field

from riot_api_wrapper.riot.dto.model import DtoModel

class PerkStatsDto(DtoModel):
    defense: int = 0
    flex: int = 0
    offense: int = 0

class PerkStyleSelectionDto(DtoModel):
    perk: int = 0
    var1: int = 0
    var2: int = 0
    var3: int = 0

class PerkStyleDto(DtoModel):
    description: str = ''
    selections: list[PerkStyleSelectionDto] = []
    style: int = 0

class PerksDto(DtoModel):
    stat_perks: PerkStatsDto = Field(default_factory=PerkStatsDto)
    styles: list[PerkStyleDto] = []