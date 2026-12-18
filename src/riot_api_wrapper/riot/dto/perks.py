from riot_api_wrapper.riot.dto.model import DtoModel

class PerksDto(DtoModel):
    perk_ids: list[int] = []
    perk_style: int = 0
    perk_sub_style: int = 0